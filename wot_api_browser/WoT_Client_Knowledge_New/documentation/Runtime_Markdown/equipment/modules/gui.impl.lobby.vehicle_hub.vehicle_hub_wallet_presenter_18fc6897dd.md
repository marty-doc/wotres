# gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter
- **Objects:** 26
- **Updated:** 2026-12-02 11:14:09

## Objects

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_wallet_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CreditsProvider", 
    "CrystalProvider", 
    "FreeXpProvider", 
    "GoldProvider", 
    "VehicleHubWalletPresenter", 
    "WalletPresenter", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_exchangeRates", 
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_exchangeRates", 
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getEvents", 
    "_lobbyContext", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.VehicleHubWalletPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.WalletPresenter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_WalletPresenter__onCurrenciesUpdate", 
    "_WalletPresenter__onCurrencyAction", 
    "_WalletPresenter__onCurrencyChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._WalletPresenter__onCurrenciesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._WalletPresenter__onCurrencyAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._WalletPresenter__onCurrencyChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

## Relationships

- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider.doAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.FreeXpProvider.fillModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider.doAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider.fillModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.GoldProvider._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._WalletPresenter__onCurrencyChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._WalletPresenter__onCurrencyAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.WalletPresenter._WalletPresenter__onCurrenciesUpdate (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider.doAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CreditsProvider.fillModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.VehicleHubWalletPresenter - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.WalletPresenter (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider.doAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter.CrystalProvider.fillModel (Runtime class dictionary)