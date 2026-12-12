/* Generated from design-system.json by forge/render_layers.py. */
window.GenesisDesignSystem = {
  "version": "1.0.0",
  "revision": "2026-12-12",
  "name": "Genesis Interface Design System",
  "palette": {
    "carbon": "#101518",
    "graphite": "#242E34",
    "slate": "#40525B",
    "bone": "#F0E8D9",
    "mist": "#B6C4C5",
    "projection": "#A2D8DB",
    "brass": "#D6AE76",
    "threat": "#F19D95",
    "confirmed": "#A4D3A6",
    "edge": "#718488",
    "well": "#182428"
  },
  "space": {
    "xs": 4,
    "sm": 8,
    "md": 12,
    "lg": 16,
    "xl": 24,
    "xxl": 32
  },
  "typography": {
    "interface": "system-ui, Segoe UI, sans-serif",
    "bodyPt": 17,
    "secondaryPt": 15,
    "labelPt": 16,
    "headingPt": 24,
    "bodyLineHeight": 1.45,
    "numericStyle": "tabular-nums"
  },
  "accessibility": {
    "targetMinPt": 44,
    "targetGapPt": 8,
    "textContrast": 4.5,
    "largeOrRequiredGraphicContrast": 3,
    "portraitWidthsPt": [
      320,
      375,
      390,
      430
    ],
    "density": [
      2,
      3
    ]
  },
  "geometry": {
    "controls": {
      "cornerCutPt": 8,
      "insetPt": 4,
      "bevelPt": 1
    },
    "overlays": {
      "cornerCutPt": 12,
      "insetPt": 7,
      "bevelPt": 2
    },
    "keyLight": {
      "direction": "upper-left",
      "degrees": 40
    }
  },
  "proof": {
    "cartridge": {
      "id": "ui.command.key",
      "title": "Command cartridge",
      "width": 176,
      "height": 56,
      "margin": 18,
      "touchWidth": 176,
      "touchHeight": 56,
      "anchors": {
        "glyph": [
          0.145,
          0.5
        ],
        "label": [
          0.49,
          0.48
        ],
        "status": [
          0.84,
          0.46
        ],
        "emission": [
          0.903409,
          0.678571
        ],
        "focus": [
          0.5,
          0.5
        ]
      }
    },
    "overlay": {
      "id": "ui.container.inspection-tray",
      "title": "Inspection overlay",
      "width": 328,
      "height": 190,
      "margin": 20,
      "touchWidth": 0,
      "touchHeight": 0,
      "anchors": {
        "title": [
          0.075,
          0.18
        ],
        "body": [
          0.075,
          0.43
        ],
        "status": [
          0.075,
          0.76
        ],
        "dismiss": [
          0.88,
          0.22
        ],
        "emission": [
          0.948171,
          0.878947
        ]
      }
    }
  },
  "materials": [
    {
      "id": "ui.material.carbon",
      "name": "Carbon",
      "tones": [
        "#101518",
        "#151B1E",
        "#1D262A"
      ],
      "finish": "Near-black, matte and nonreflective.",
      "uses": "Field planes and contact recesses.",
      "recipe": "Solid fill or a restrained tone ramp.",
      "mobile": "Texture off below 80 pt. Grain ≤2% luminance."
    },
    {
      "id": "ui.material.graphite-ceramic",
      "name": "Graphite ceramic",
      "tones": [
        "#182227",
        "#242E34",
        "#40525B"
      ],
      "finish": "Fine bead-blasted ceramic with a cool shadow and a broad warm key.",
      "uses": "Cartridge and overlay housings.",
      "recipe": "Apply registered graphite detail within the exact vector silhouette. Remap the center patch to the same graphite range.",
      "mobile": "Texture uses a shared 144 pt source scale. Reduce strength at compact sizes."
    },
    {
      "id": "ui.material.brushed-steel",
      "name": "Brushed steel",
      "tones": [
        "#283438",
        "#65777B",
        "#9EABA8"
      ],
      "finish": "Directional brushing with subdued edge highlights.",
      "uses": "Rims, fasteners and thin edge inserts.",
      "recipe": "Linear banding. Keep the brush direction along the long axis of the physical piece.",
      "mobile": "Fine strokes only in inspect views. Use a two-tone rim at mobile size."
    },
    {
      "id": "ui.material.oxide-brass",
      "name": "Oxide brass",
      "tones": [
        "#514133",
        "#8E7052",
        "#D6AE76"
      ],
      "finish": "Muted mineral warmth with tarnished recesses.",
      "uses": "Registration notches, mechanical edge plates and tactile grip trim.",
      "recipe": "Three-stop albedo ramp, matte edge and localized warm key.",
      "mobile": "One narrow edge on compact parts. Keep it distinct from a warning icon."
    },
    {
      "id": "ui.material.recessed-glass",
      "name": "Recessed glass",
      "tones": [
        "#121A1E",
        "#182428",
        "#304349"
      ],
      "finish": "Dark dense reading plane with a shallow inner bevel.",
      "uses": "Overlay interior, telemetry well and inspection aperture.",
      "recipe": "Opaque underlay plus a clipped soft top-edge reflection.",
      "mobile": "No bright reflection under live text. Preserve contrast across crop sizes."
    },
    {
      "id": "ui.material.frosted-emitter",
      "name": "Frosted emitter",
      "tones": [
        "#3B565B",
        "#67979A",
        "#A2D8DB"
      ],
      "finish": "Diffuse cyan body with a narrow soft core.",
      "uses": "Static state rail and source slit.",
      "recipe": "Author the emitter geometry once. Use a separately exported luma mask for light.",
      "mobile": "Keep the core ≥1 pt. Fresnel and bloom are optional future rendering."
    },
    {
      "id": "ui.material.projection-surface",
      "name": "Projection surface",
      "tones": [
        "#22383E",
        "#537D81",
        "#A2D8DB"
      ],
      "finish": "Low-spill cyan applied locally over a darker surface.",
      "uses": "Target outlines, projection panel edges and telemetry trace.",
      "recipe": "Vector outline plus optional clipped low-opacity fill.",
      "mobile": "Keep labels on opaque reading planes. Prefer line and shape over glow."
    },
    {
      "id": "ui.material.technical-woven-backing",
      "name": "Technical woven backing",
      "tones": [
        "#151A1C",
        "#252E31",
        "#3B484B"
      ],
      "finish": "Dense cross-grain with quiet contrast, soft textile falloff.",
      "uses": "Case backing, stage padding and behind removable hardware.",
      "recipe": "Procedural twill at larger sizes. Tone-only flat specimen at compact size.",
      "mobile": "Avoid discontinuities and moiré. Hide weave below 96 pt."
    }
  ],
  "families": {
    "controls": [
      {
        "id": "ui.control.primary-button",
        "name": "Primary button",
        "silhouette": "Clipped action plate",
        "role": "The single high-priority local verb.",
        "parts": "Well, cut corner, bevel, live label and focus ring.",
        "states": [
          "default",
          "pressed",
          "focused",
          "disabled",
          "pending",
          "confirmed"
        ]
      },
      {
        "id": "ui.control.secondary-button",
        "name": "Secondary button",
        "silhouette": "Flat recessed key",
        "role": "Supporting navigation or reversible act.",
        "parts": "Divider, live label and independent focus.",
        "states": [
          "default",
          "pressed",
          "focused",
          "disabled",
          "pending"
        ]
      },
      {
        "id": "ui.command.key",
        "name": "Command cartridge",
        "silhouette": "Keyed stepped cartridge",
        "role": "A tangible command object with a thumb-facing keyway.",
        "parts": "Grip rib, glyph well, mask rail and live verb.",
        "states": [
          "default",
          "pressed",
          "focused",
          "selected",
          "disabled",
          "pending",
          "confirmed",
          "warning",
          "destructive"
        ]
      },
      {
        "id": "ui.control.icon-button",
        "name": "Icon button",
        "silhouette": "Compact equipment stud",
        "role": "Familiar ancillary action with accessible name.",
        "parts": "Glyph well and independent rectangular hit region.",
        "states": [
          "default",
          "pressed",
          "focused",
          "selected",
          "disabled",
          "pending"
        ]
      },
      {
        "id": "ui.control.toggle",
        "name": "Toggle",
        "silhouette": "Two-position latch",
        "role": "A persistent binary setting with reversible state.",
        "parts": "Track, thumb, state name and focus outline.",
        "states": [
          "default",
          "pressed",
          "focused",
          "selected",
          "disabled"
        ]
      },
      {
        "id": "ui.control.segmented",
        "name": "Segmented control",
        "silhouette": "Receiver rail with sliding-key sockets",
        "role": "Small group of mutually exclusive choices, rendered statically.",
        "parts": "Divider, named options and keyed selected underbar.",
        "states": [
          "default",
          "pressed",
          "focused",
          "selected",
          "disabled",
          "pending"
        ]
      },
      {
        "id": "ui.navigation.index-tab",
        "name": "Navigation tab",
        "silhouette": "Index tab",
        "role": "Current surface and adjacent destinations.",
        "parts": "Static tab silhouette, underline and selected semantics.",
        "states": [
          "default",
          "pressed",
          "focused",
          "selected",
          "disabled"
        ]
      },
      {
        "id": "ui.control.dismiss",
        "name": "Close / dismiss",
        "silhouette": "Square edge tool",
        "role": "Dismiss the local disclosure and restore prior focus.",
        "parts": "Cross glyph and action label or accessible name.",
        "states": [
          "default",
          "pressed",
          "focused",
          "disabled"
        ]
      },
      {
        "id": "ui.control.disclosure",
        "name": "Expand / collapse",
        "silhouette": "Edge toggle with chevron",
        "role": "Reveal or hide content with the same anchor.",
        "parts": "Directional chevron, separator and expanded semantics.",
        "states": [
          "default",
          "pressed",
          "focused",
          "selected",
          "disabled"
        ]
      },
      {
        "id": "ui.control.destructive-button",
        "name": "Destructive action button",
        "silhouette": "Warning-cut action plate",
        "role": "Explicit destructive verb within its applicable confirmation.",
        "parts": "Hazard notch, warning glyph, live verb and focus ring.",
        "states": [
          "default",
          "pressed",
          "focused",
          "disabled",
          "pending",
          "destructive"
        ]
      }
    ],
    "overlays": [
      {
        "id": "ui.container.inspection-tray",
        "name": "Inspection overlay",
        "silhouette": "Clipped recessed aperture",
        "role": "Inspect one world object, gear piece or visible actor.",
        "parts": "Housing and inner rim, scrollable live content, labeled dismissal.",
        "states": [
          "default",
          "focused",
          "disabled",
          "pending",
          "confirmed",
          "warning"
        ]
      },
      {
        "id": "ui.container.dialogue-overlay",
        "name": "Dialogue overlay",
        "silhouette": "Wide speaker plate",
        "role": "Frame a speaker and a brief reply near the scene.",
        "parts": "Reading plane, speaker label, optional portrait socket.",
        "states": [
          "default",
          "focused",
          "pending"
        ]
      },
      {
        "id": "ui.surface.narrative-surface",
        "name": "Narrative surface",
        "silhouette": "Open reading plane",
        "role": "Long-form narration or scene context with increased text size.",
        "parts": "Scrim, divider and full-measure native text.",
        "states": [
          "default",
          "focused"
        ]
      },
      {
        "id": "ui.container.confirmation-dialog",
        "name": "Confirmation dialog",
        "silhouette": "Wider clipped housing with action shelf",
        "role": "Ask about one explicit consequence.",
        "parts": "Heading, descriptive copy, separate close/cancel and commit regions.",
        "states": [
          "default",
          "focused",
          "pending",
          "warning",
          "destructive"
        ]
      },
      {
        "id": "ui.container.context-tooltip",
        "name": "Contextual tooltip",
        "silhouette": "Small keyed annotation",
        "role": "Brief optional help, reachable by keyboard or touch.",
        "parts": "Opaque label plate and optional callout tail.",
        "states": [
          "default",
          "focused"
        ]
      },
      {
        "id": "ui.container.notification",
        "name": "Notification surface",
        "silhouette": "Edge-mounted receipt plate",
        "role": "Announce a meaningful system result and make it recoverable.",
        "parts": "Tone notch, outcome glyph and live status.",
        "states": [
          "default",
          "confirmed",
          "warning"
        ]
      },
      {
        "id": "ui.container.status-overlay",
        "name": "Status overlay",
        "silhouette": "Inset telemetry strip",
        "role": "Show persistent conditions available to the player.",
        "parts": "Badges, label, dividers and separated value socket.",
        "states": [
          "default",
          "pending",
          "confirmed",
          "warning"
        ]
      },
      {
        "id": "ui.container.bottom-drawer",
        "name": "Expandable bottom drawer",
        "silhouette": "Recessed tray with top handle",
        "role": "Stage short inspection or controls in the thumb band.",
        "parts": "Grip rib, title, safe-area action shelf and native disclosure.",
        "states": [
          "default",
          "focused",
          "selected",
          "pending"
        ]
      },
      {
        "id": "ui.container.selection",
        "name": "Selection container",
        "silhouette": "Nested socket with split corners",
        "role": "Frame current selectable items and expose selected state.",
        "parts": "Choice list, glyph slot, bracket layer and selection text.",
        "states": [
          "default",
          "focused",
          "selected",
          "disabled",
          "pending"
        ]
      },
      {
        "id": "ui.container.modal-housing",
        "name": "General-purpose modal housing",
        "silhouette": "Shielded reading aperture",
        "role": "Host focused content in an accessible dialog shell.",
        "parts": "Corner caps, backdrop, heading socket and dynamic scroll region.",
        "states": [
          "default",
          "focused",
          "pending",
          "warning"
        ]
      }
    ]
  },
  "primitives": [
    {
      "id": "ui.chrome.cut-corner",
      "name": "Cut corner",
      "detail": "One clipped edge in the outer path. 8 pt on controls, 12 pt on overlays."
    },
    {
      "id": "ui.chrome.beveled-rim",
      "name": "Beveled rim",
      "detail": "One 1–2 pt contrast step and an inset edge. Preserve under slicing."
    },
    {
      "id": "ui.chrome.contact-shadow",
      "name": "Contact shadow",
      "detail": "Grounded alpha layer offset 2–3 pt. Keep clear of live glyphs."
    },
    {
      "id": "ui.surface.recessed-well",
      "name": "Recessed surface",
      "detail": "Opaque graphite floor and top inner lip. Contrast is checked after compositing."
    },
    {
      "id": "ui.material.emission-mask",
      "name": "Emission mask",
      "detail": "Grayscale luma, 0 off and 255 full. Register to the same canvas as its housing."
    },
    {
      "id": "ui.chrome.divider",
      "name": "Divider",
      "detail": "Vector 1 pt line. Use only where it clarifies grouping."
    },
    {
      "id": "ui.chrome.glyph-well",
      "name": "Glyph well",
      "detail": "22–24 pt visual socket. Action identifiers remain native."
    },
    {
      "id": "ui.chrome.grip-rib",
      "name": "Grip rib",
      "detail": "Two or three directional shallow grooves. Avoid implying a second target."
    },
    {
      "id": "ui.spatial.corner-bracket",
      "name": "Corner bracket",
      "detail": "Paired 1–2 pt corners outside the content plane. Keep focus distinct."
    },
    {
      "id": "ui.status.socket",
      "name": "Status socket",
      "detail": "Stable named anchor for a glyph and label. Preserve primary identity and content."
    }
  ],
  "states": [
    {
      "id": "default",
      "name": "Default",
      "appearance": "Raised face and steady rim.",
      "semantics": "Normal semantics."
    },
    {
      "id": "pressed",
      "name": "Pressed",
      "appearance": "Recessed inner line and a 1 pt inset contact edge.",
      "semantics": "Use press state during activation."
    },
    {
      "id": "focused",
      "name": "Focused",
      "appearance": "Continuous high-contrast outline outside the housing.",
      "semantics": "Keep visible focus while keyboard navigating. Can coexist with selected."
    },
    {
      "id": "selected",
      "name": "Selected",
      "appearance": "Keyed triangular notch and persistent selected label.",
      "semantics": "For the applicable control, expose aria-pressed, aria-selected or checked semantics."
    },
    {
      "id": "disabled",
      "name": "Disabled",
      "appearance": "Hatched edge patch and written Unavailable state where useful.",
      "semantics": "Native disabled semantics or aria-disabled when the reason needs focus. Keep text legible."
    },
    {
      "id": "pending",
      "name": "Pending",
      "appearance": "Static hourglass and label. The action area keeps its size.",
      "semantics": "Reflect known status with aria-busy and a concise status announcement in real use."
    },
    {
      "id": "confirmed",
      "name": "Confirmed",
      "appearance": "Check in a dedicated socket with receipt label.",
      "semantics": "Use a status message driven by the result source."
    },
    {
      "id": "warning",
      "name": "Warning",
      "appearance": "Triangle and exclamation with a plain-language label.",
      "semantics": "Use a visible warning message linked to the relevant control."
    },
    {
      "id": "destructive",
      "name": "Destructive",
      "appearance": "Distinct angled endcap and explicit consequence verb.",
      "semantics": "Keep confirmation and focus order clear. Shape and label remain visible in grayscale."
    }
  ]
};
