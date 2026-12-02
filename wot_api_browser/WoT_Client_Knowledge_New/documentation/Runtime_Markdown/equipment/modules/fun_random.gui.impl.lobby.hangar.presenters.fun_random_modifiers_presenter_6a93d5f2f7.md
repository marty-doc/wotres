# fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter
- **Objects:** 34
- **Updated:** 2026-12-02 10:59:42

## Objects

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_modifiers_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FunRandomDomainTooltipView", 
    "FunRandomModifiersPresenter", 
    "FunSubModesWatcher", 
    "ModifiersPresenter", 
    "R", 
    "absolute_import", 
    "hasDesiredSubMode"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesHolder, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_updateData", 
    "createToolTipContent", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ModifiersPresenter__invalidateModifiersDomains", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_updateData", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._ModifiersPresenter__invalidateModifiersDomains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifiersDomains)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Security and Validation

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

## Relationships

- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter - **INHERITS** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._updateData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView - **INHERITS** -> battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModeHolder (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._updateData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._ModifiersPresenter__invalidateModifiersDomains (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter.getModifiersDataProvider (Runtime class dictionary)