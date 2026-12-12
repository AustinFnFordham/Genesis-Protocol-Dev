/* Generated from catalog.json by forge/manufacture.py. */
window.GenesisCollection = {
  "version": "0.2.0",
  "designSystem": "1.0.0",
  "priorRegistration": "UI-01.1",
  "status": "candidate",
  "illumination": {
    "default": "focal",
    "modes": [
      [
        "focal",
        "One Focal Cue"
      ],
      [
        "off",
        "Off"
      ],
      [
        "all",
        "All Accents"
      ]
    ],
    "treatments": [
      {
        "id": "dormant",
        "name": "Dormant",
        "opacity": 0,
        "tone": "projection",
        "rank": 0,
        "rule": "Shell and shape carry the read."
      },
      {
        "id": "ambient",
        "name": "Ambient",
        "opacity": 0.14,
        "tone": "projection",
        "rank": 0,
        "rule": "A low instrument datum beneath the dominant object."
      },
      {
        "id": "focal",
        "name": "Focal",
        "opacity": 0.88,
        "tone": "projection",
        "rank": 2,
        "rule": "Active attention lands on the designated action or object."
      },
      {
        "id": "selected",
        "name": "Selected",
        "opacity": 0.68,
        "tone": "projection",
        "rank": 1,
        "rule": "Persistent selected notch and state label."
      },
      {
        "id": "warning",
        "name": "Warning",
        "opacity": 0.76,
        "tone": "brass",
        "rank": 3,
        "rule": "A visible triangle and warning text remain under every budget."
      },
      {
        "id": "destructive",
        "name": "Destructive",
        "opacity": 0.7,
        "tone": "threat",
        "rank": 4,
        "rule": "An angled endcap and explicit consequence verb remain visible."
      },
      {
        "id": "disabled",
        "name": "Disabled",
        "opacity": 0,
        "tone": "mist",
        "rank": -1,
        "rule": "A hatched boundary and readable availability cue. The source is dark."
      }
    ]
  },
  "components": [
    {
      "key": "primary",
      "batch": "A",
      "id": "ui.command.key",
      "name": "Primary command",
      "shape": "Keyed cartridge",
      "kind": "control",
      "layout": "command",
      "width": 176,
      "height": 56,
      "insets": [
        34,
        24,
        10,
        16
      ],
      "slices": [
        18,
        18,
        18,
        18
      ],
      "finish": "B",
      "treatment": "focal",
      "icon": "inspect",
      "label": "Inspect",
      "body": "",
      "description": "Machined graphite keyway and one protected emitter lane.",
      "reuse": "cartridge",
      "materials": [
        "graphite-ceramic",
        "brushed-steel",
        "recessed-glass",
        "frosted-emitter"
      ]
    },
    {
      "key": "secondary",
      "batch": "A",
      "id": "ui.control.secondary-button",
      "name": "Secondary action",
      "shape": "Shallow shoulder plate",
      "kind": "control",
      "layout": "action",
      "width": 142,
      "height": 48,
      "insets": [
        15,
        16,
        8,
        11
      ],
      "slices": [
        14,
        14,
        14,
        14
      ],
      "finish": "A",
      "treatment": "ambient",
      "icon": "talk",
      "label": "Talk",
      "body": "",
      "description": "Shallow shoulder cut, brushed lip and a quiet reading bed.",
      "materials": [
        "graphite-ceramic",
        "brushed-steel",
        "recessed-glass",
        "frosted-emitter"
      ]
    },
    {
      "key": "tertiary",
      "batch": "A",
      "id": "ui.control.tertiary-button",
      "name": "Tertiary action",
      "shape": "Open index rail",
      "kind": "control",
      "layout": "action",
      "width": 132,
      "height": 44,
      "insets": [
        12,
        13,
        7,
        10
      ],
      "slices": [
        12,
        12,
        12,
        12
      ],
      "finish": "A",
      "treatment": "dormant",
      "icon": "plan",
      "label": "Journal",
      "body": "",
      "description": "Open graphite index with an etched footer and little shadow.",
      "materials": [
        "carbon",
        "brushed-steel",
        "frosted-emitter"
      ]
    },
    {
      "key": "icon",
      "batch": "B",
      "id": "ui.control.icon-button",
      "name": "Icon-only control",
      "shape": "Recessed instrument stud",
      "kind": "control",
      "layout": "icon",
      "width": 52,
      "height": 48,
      "insets": [
        10,
        10,
        8,
        9
      ],
      "slices": [
        15,
        15,
        15,
        15
      ],
      "finish": "A",
      "treatment": "ambient",
      "icon": "roll",
      "label": "Roll preview",
      "body": "",
      "description": "Compact octagonal stud with a circular glyph well.",
      "materials": [
        "graphite-ceramic",
        "brushed-steel",
        "recessed-glass",
        "frosted-emitter"
      ]
    },
    {
      "key": "close",
      "batch": "B",
      "id": "ui.control.dismiss",
      "name": "Close control",
      "shape": "Corner brace",
      "kind": "control",
      "layout": "icon",
      "width": 44,
      "height": 44,
      "insets": [
        9,
        9,
        8,
        8
      ],
      "slices": [
        14,
        14,
        14,
        14
      ],
      "finish": "A",
      "treatment": "dormant",
      "icon": "close",
      "label": "Close inspection",
      "body": "",
      "description": "Quiet corner-mounted brace with an uninterrupted center.",
      "materials": [
        "graphite-ceramic",
        "brushed-steel",
        "recessed-glass",
        "frosted-emitter"
      ]
    },
    {
      "key": "expand",
      "batch": "B",
      "id": "ui.control.disclosure",
      "name": "Expand control",
      "shape": "Thumb key",
      "kind": "control",
      "layout": "icon",
      "width": 52,
      "height": 44,
      "insets": [
        9,
        9,
        8,
        9
      ],
      "slices": [
        15,
        15,
        15,
        15
      ],
      "finish": "A",
      "treatment": "dormant",
      "icon": "expand",
      "label": "Expand details",
      "body": "",
      "description": "Tapered thumb tab with a shallow lower seam.",
      "materials": [
        "graphite-ceramic",
        "brushed-steel",
        "recessed-glass",
        "frosted-emitter"
      ]
    },
    {
      "key": "toggle",
      "batch": "B",
      "id": "ui.control.toggle",
      "name": "Toggle control",
      "shape": "Latch assembly",
      "kind": "control",
      "layout": "toggle",
      "width": 194,
      "height": 52,
      "insets": [
        15,
        24,
        12,
        12
      ],
      "slices": [
        17,
        17,
        17,
        17
      ],
      "finish": "A",
      "treatment": "selected",
      "icon": "pin",
      "label": "Pin details",
      "body": "Pinned",
      "description": "Wide latch with a native position mark and state wording.",
      "materials": [
        "graphite-ceramic",
        "brushed-steel",
        "recessed-glass",
        "frosted-emitter"
      ]
    },
    {
      "key": "inspection",
      "batch": "C",
      "id": "ui.container.inspection-tray",
      "name": "Inspection overlay",
      "shape": "Recessed aperture",
      "kind": "overlay",
      "layout": "inspection",
      "width": 328,
      "height": 190,
      "insets": [
        23,
        22,
        19,
        25
      ],
      "slices": [
        20,
        20,
        20,
        20
      ],
      "finish": "B",
      "treatment": "ambient",
      "icon": "inspect",
      "label": "Signal coupler",
      "body": "Copper contacts and a cracked ceramic collar.",
      "description": "The original inspection housing with a native heading, object copy and independent close socket.",
      "reuse": "overlay",
      "materials": [
        "graphite-ceramic",
        "brushed-steel",
        "recessed-glass",
        "frosted-emitter"
      ]
    },
    {
      "key": "modal",
      "batch": "C",
      "id": "ui.container.modal-housing",
      "name": "General-purpose modal",
      "shape": "Double-stepped vault",
      "kind": "overlay",
      "layout": "dialog",
      "width": 328,
      "height": 176,
      "insets": [
        24,
        23,
        20,
        24
      ],
      "slices": [
        22,
        22,
        22,
        22
      ],
      "finish": "B",
      "treatment": "ambient",
      "icon": "plan",
      "label": "Field journal",
      "body": "The lower station door was left ajar.",
      "description": "Double-step top and lower bead with a roomy neutral reading plane.",
      "materials": [
        "graphite-ceramic",
        "brushed-steel",
        "recessed-glass",
        "frosted-emitter"
      ]
    },
    {
      "key": "confirmation",
      "batch": "C",
      "id": "ui.container.confirmation-dialog",
      "name": "Confirmation housing",
      "shape": "Asymmetric safeguard",
      "kind": "overlay",
      "layout": "confirmation",
      "width": 328,
      "height": 156,
      "insets": [
        28,
        23,
        19,
        24
      ],
      "slices": [
        58,
        20,
        21,
        22
      ],
      "finish": "B",
      "treatment": "warning",
      "icon": "warning",
      "label": "Discard this draft?",
      "body": "The draft plan will be removed from the rehearsal tray.",
      "description": "A protected amber datum and square right end mark an explicit decision.",
      "materials": [
        "graphite-ceramic",
        "oxide-brass",
        "recessed-glass",
        "frosted-emitter"
      ]
    },
    {
      "key": "tooltip",
      "batch": "D",
      "id": "ui.container.context-tooltip",
      "name": "Tooltip",
      "shape": "Pointer annotation plate",
      "kind": "overlay",
      "layout": "tooltip",
      "width": 228,
      "height": 72,
      "insets": [
        14,
        14,
        8,
        19
      ],
      "slices": [
        14,
        15,
        17,
        42
      ],
      "finish": "A",
      "treatment": "dormant",
      "icon": "info",
      "label": "Locator marker",
      "body": "Marks the inspection point.",
      "description": "A compact plate with its tail outside the reading plane.",
      "materials": [
        "graphite-ceramic",
        "brushed-steel",
        "recessed-glass",
        "frosted-emitter"
      ]
    },
    {
      "key": "notification",
      "batch": "D",
      "id": "ui.container.notification",
      "name": "Notification",
      "shape": "Offset receipt plate",
      "kind": "overlay",
      "layout": "receipt",
      "width": 312,
      "height": 76,
      "insets": [
        25,
        15,
        9,
        15
      ],
      "slices": [
        16,
        16,
        17,
        23
      ],
      "finish": "A",
      "treatment": "ambient",
      "icon": "confirmed",
      "label": "Field note saved",
      "body": "The observation is in the journal.",
      "description": "Offset leading seal and two text lines on an opaque receipt bed.",
      "materials": [
        "graphite-ceramic",
        "brushed-steel",
        "recessed-glass",
        "frosted-emitter"
      ]
    },
    {
      "key": "status",
      "batch": "D",
      "id": "ui.container.status-overlay",
      "name": "Status overlay",
      "shape": "Inset telemetry rail",
      "kind": "overlay",
      "layout": "status",
      "width": 296,
      "height": 56,
      "insets": [
        16,
        16,
        8,
        12
      ],
      "slices": [
        15,
        16,
        15,
        18
      ],
      "finish": "A",
      "treatment": "ambient",
      "icon": "radio",
      "label": "Relay signal",
      "body": "Intermittent",
      "description": "Low telemetry rail with distinct icon, label and live value positions.",
      "materials": [
        "graphite-ceramic",
        "brushed-steel",
        "recessed-glass",
        "frosted-emitter"
      ]
    }
  ]
};
