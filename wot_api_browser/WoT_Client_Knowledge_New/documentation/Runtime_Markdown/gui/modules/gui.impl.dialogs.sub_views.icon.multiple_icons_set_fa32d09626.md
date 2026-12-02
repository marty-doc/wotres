# gui.impl.dialogs.sub_views.icon.multiple_icons_set

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.sub_views.icon.multiple_icons_set
- **Objects:** 71
- **Updated:** 2026-12-02 11:06:16

## Objects

### gui.impl.dialogs.sub_views.icon.multiple_icons_set

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/sub_views/icon/multiple_icons_set.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "IconPositionLogicEnum", 
    "IconSetData", 
    "IconViewModel", 
    "ImageSubstitutionViewModel", 
    "MultipleIconsSet", 
    "MultipleIconsSetViewModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "_addIconResIdsToViewModelArray", 
    "_addLayersResIdsToViewModelArray", 
    "_populateImageSubstitutionModel", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconPositionLogicEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOTTOMALIGNMENT", 
    "CENTREDANDTHROUGHCONTENT", 
    "MOVECONTENTBELOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconPositionLogicEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconPositionLogicEnum"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

IconSetData(iconRes, label, imageSubstitutions)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "iconRes", 
    "imageSubstitutions", 
    "label"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new IconSetData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new IconSetData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.iconRes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.imageSubstitutions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIconLabelType", 
    "getPath", 
    "iconLabel", 
    "setPath"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.getIconLabelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.getPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.iconLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.setPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getMarginBottom", 
    "getMarginLeft", 
    "getMarginRight", 
    "getMarginTop", 
    "getPath", 
    "getPlaceholder", 
    "setMarginBottom", 
    "setMarginLeft", 
    "setMarginRight", 
    "setMarginTop", 
    "setPath", 
    "setPlaceholder"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginBottom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginRight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getPlaceholder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginBottom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginRight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setPlaceholder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconResIDList, backgroundResIDList, overlayResIDList, iconPositionLogic, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getBackgrounds", 
    "getBackgroundsType", 
    "getIconPositionLogic", 
    "getIcons", 
    "getIconsType", 
    "getOverlays", 
    "getOverlaysType", 
    "setBackgrounds", 
    "setIconPositionLogic", 
    "setIcons", 
    "setOverlays"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getBackgrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getBackgroundsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIconPositionLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIconsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getOverlays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getOverlaysType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setBackgrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setIconPositionLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setOverlays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.R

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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl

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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings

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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set._addIconResIdsToViewModelArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (source, target)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set._addLayersResIdsToViewModelArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (source, target)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set._populateImageSubstitutionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (substitution)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.iconLabel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.getPath (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.setPath (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.getIconLabelType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginBottom (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginTop (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginRight (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginLeft (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginTop (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginBottom (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginLeft (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getPath (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginRight (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setPlaceholder (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setPath (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getPlaceholder (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getOverlaysType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getBackgroundsType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setIconPositionLogic (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setBackgrounds (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setIcons (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIconsType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIconPositionLogic (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getBackgrounds (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIcons (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setOverlays (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getOverlays (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._make (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.imageSubstitutions (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.label (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.iconRes (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._replace (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._asdict (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.clear (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.flags (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.model (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconPositionLogicEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconPositionLogicEnum - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconPositionLogicEnum._member_type_ (Runtime class dictionary)