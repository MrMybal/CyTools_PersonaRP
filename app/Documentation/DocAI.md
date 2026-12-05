# Documentation integration notes for coding assistants

This file is for assistants working on the application's documentation. The human manual opens through Documentation.html. Do not import this file into its content, navigation or search index.

```json
{
  "application": "CyTools_PersonaRP",
  "version": "0.1.8",
  "entry": "Documentation.html",
  "manifest": "DocData/manifest.json",
  "defaultLocale": "en",
  "publishedLocales": [
    "en",
    "fr"
  ],
  "modules": [
    "gallery",
    "image"
  ]
}
```

## Human reader first

Write the manual for people using the application: clear tasks, useful examples, readable media captions and accessible controls. Preserve the application's own terminology and logo. Show complete labels in tooltips when space requires truncation.

Keep documentation build instructions, AI instructions, migration inventories, audit results and verification history outside the human manual. Store assistant guidance in this DocAI.md sidecar, and keep private working records in the source repository. Mark existing internal Markdown with audience: internal or audience: ai to exclude it from an export.

## Languages

English is the source/default language; a complete French translation is mandatory. Keep the same page IDs and explicit anchors across translations. Translate prose, titles, descriptions, captions, annotations and media explanations; code and API identifiers retain their proper spelling. Do not copy original-language prose into another locale, use placeholders, or declare a partially translated manual complete.

The build fails before publishing when English or French has missing/empty pages or explicitly outdated sourceRevision values. Additional incomplete locales are withheld. This structural check cannot judge translation quality: read the translations before publishing. Do not restore a mixed-language fallback banner or expose incomplete languages in the selector.

## Files and integration

Ship Documentation.html, this DocAI.md, and the complete DocData directory together. The HTML is the reader itself; all runtime scripts, media, styles, notices, manifests and optional version exports are inside DocData. Open the HTML through file:// with no web server, runtime CDN or remote font.

Source Markdown, asset inputs, tooling and the build configuration belong in App/.CyDocBuild/. The CLI looks for .CyDocBuild/cydoc.config.json by default; its output is the sibling App/Documentation/. Edit those inputs and rebuild. Do not edit generated data.js or manifest.json by hand. Authored media and logos use logical assets/ paths; do not prepend DocData in the source content. Custom readers use context.assetUrl for display and retain logical paths for binary providers and annotation identities.

Review documentation against the application's current UI, behavior and public APIs, then correct obsolete descriptions. Organize topics and subpages as a tree. Public function APIs, signatures, includes, imports and modules may be documented; never publish raw source listings or implementation bodies. apiIndex creates API-only references; the legacy sourceIndex option does not restore source browsing. Keep source trees outside the manual's assets.

Select only useful optional modules. A gallery also needs each item's reader; only mesh requires Three.js. Keep image enlargement inside the documentation window and preserve keyboard, touch and Escape controls.

Use Documentation.html#/LOCALE/PAGE/ANCHOR for contextual help, with correctly encoded stable IDs. Preserve existing deep links or add validated aliases. Legacy index.html files may remain solely as compatibility redirects. Test the exported manual and the application's help entry on the target platform; report only checks actually performed.


# CyTools_PersonaRP — application integration

Use the installed private Python interpreter and `app/tool.py`. CLI inspection: `describe`, `list-operations`, and `describe-operation OPERATION_ID`; MCP: `mcp`. File inputs accept readable absolute paths and are automatically imported into the task. Export wanted outputs before finishing a temporary task. Never accept a model licence or file modification confirmation for the user.

## Public operation contracts

```json
[
  {
    "id": "chat",
    "name": "Talk to a character",
    "description": "Generate an in-character reply. Returns the dialogue, the delivery annotations, and when the sheet asks for it a scene directive describing appearance, movement and camera for an image or video tool. The directive is data, never spoken.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          },
          "title": "Inline character sheet",
          "description": "Used instead of persona_id when you do not want to store the character. One of the two is required."
        },
        "text": {
          "type": "string",
          "default": "",
          "title": "Your message",
          "maxLength": 24000,
          "x-cy-kind": "MultilineString"
        },
        "session_id": {
          "type": "string",
          "default": "",
          "title": "Session",
          "maxLength": 80
        },
        "history": {
          "type": "array",
          "default": [],
          "maxItems": 500,
          "title": "Conversation so far",
          "description": "Only used when no session_id is given.",
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "role",
              "content"
            ],
            "properties": {
              "role": {
                "type": "string",
                "enum": [
                  "user",
                  "assistant"
                ]
              },
              "content": {
                "type": "string",
                "maxLength": 40000
              }
            }
          }
        },
        "world_id": {
          "type": "string",
          "default": "",
          "title": "World override",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "include_cast": {
          "type": "boolean",
          "default": true,
          "title": "Tell the character who else lives in this world"
        },
        "want_scene": {
          "type": "string",
          "enum": [
            "auto",
            "yes",
            "no"
          ],
          "default": "auto",
          "title": "Ask for a scene description",
          "description": "auto follows the character sheet."
        },
        "speak": {
          "type": "string",
          "enum": [
            "auto",
            "yes",
            "no"
          ],
          "default": "auto",
          "title": "Render the reply as audio"
        },
        "save": {
          "type": "boolean",
          "default": true,
          "title": "Append this turn to the session"
        },
        "llm_model": {
          "type": "string",
          "default": "",
          "title": "Conversation model",
          "maxLength": 60
        },
        "device": {
          "type": "string",
          "enum": [
            "",
            "cpu",
            "cuda"
          ],
          "default": "",
          "title": "Compute device",
          "description": "Empty keeps the device recorded on the character sheet."
        },
        "temperature": {
          "type": [
            "number",
            "null"
          ],
          "minimum": 0,
          "maximum": 2,
          "default": null
        },
        "response_length": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 16,
          "maximum": 4096,
          "default": null
        },
        "seed": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": -1,
          "maximum": 2147483647,
          "default": null
        },
        "threads": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 1,
          "maximum": 64,
          "default": null
        },
        "keep_loaded": {
          "type": "boolean",
          "default": false,
          "title": "Keep the model in memory between replies"
        }
      },
      "required": [
        "text"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "text": {
          "type": "string"
        },
        "dialogue": {
          "type": "string"
        },
        "spoken": {
          "type": "string"
        },
        "scene": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "kind": {
              "type": "string",
              "default": "cy.persona.scene"
            },
            "version": {
              "type": "integer",
              "default": 1
            },
            "persona_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Persona"
            },
            "persona_name": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Character"
            },
            "beat": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Beat",
              "description": "One line naming the moment."
            },
            "appearance": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Appearance in this shot"
            },
            "pose": {
              "type": "string",
              "maxLength": 800,
              "default": "",
              "title": "Pose"
            },
            "expression": {
              "type": "string",
              "maxLength": 600,
              "default": "",
              "title": "Expression"
            },
            "action": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Action"
            },
            "motion": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Movement",
              "items": {
                "type": "object",
                "title": "Movement beat",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "at": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 600.0,
                    "default": 0.0
                  },
                  "action": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Action"
                  }
                }
              }
            },
            "camera": {
              "type": "object",
              "title": "Camera",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "shot": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Shot"
                },
                "angle": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Angle"
                },
                "lens": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Lens"
                },
                "movement": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Movement"
                }
              }
            },
            "setting": {
              "type": "object",
              "title": "Setting",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "location": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Time of day"
                },
                "weather": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "",
                  "title": "Weather"
                },
                "lighting": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Lighting"
                },
                "background": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Background"
                }
              }
            },
            "mood": {
              "type": "string",
              "maxLength": 300,
              "default": "",
              "title": "Mood"
            },
            "duration_seconds": {
              "type": "number",
              "minimum": 0.0,
              "maximum": 600.0,
              "default": 0.0
            },
            "aspect_ratio": {
              "type": "string",
              "maxLength": 20,
              "default": "",
              "title": "Aspect ratio"
            },
            "image_prompt": {
              "type": "string",
              "maxLength": 3000,
              "default": "",
              "title": "Image prompt"
            },
            "video_prompt": {
              "type": "string",
              "maxLength": 3000,
              "default": "",
              "title": "Video prompt"
            },
            "negative_prompt": {
              "type": "string",
              "maxLength": 1500,
              "default": "",
              "title": "Negative prompt"
            },
            "renderings": {
              "type": "object",
              "default": {},
              "title": "Tool-specific forms",
              "additionalProperties": {
                "type": [
                  "object",
                  "array",
                  "string"
                ]
              }
            }
          }
        },
        "sceneError": {
          "type": "string"
        },
        "rawScene": {
          "type": "string"
        },
        "prompts": {
          "type": "object"
        },
        "annotations": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "history": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "sessionId": {
          "type": "string"
        },
        "audioFile": {
          "type": "string"
        },
        "voiceError": {
          "type": "string"
        },
        "file": {
          "type": "string"
        },
        "sessionFile": {
          "type": "string"
        },
        "context": {
          "type": "object"
        },
        "seconds": {
          "type": "number"
        },
        "reused": {
          "type": "boolean"
        },
        "mimeType": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "ramBytes": 1073741824,
      "cpuThreads": 4,
      "diskBytes": 268435456
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "preview_prompt",
    "name": "Preview the assembled prompt",
    "description": "Show exactly what the model will receive for this character, including which sections did not fit the context budget. Loads nothing.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "text": {
          "type": "string",
          "default": "",
          "title": "Message",
          "maxLength": 24000,
          "x-cy-kind": "MultilineString"
        },
        "session_id": {
          "type": "string",
          "default": "",
          "title": "Session",
          "maxLength": 80
        },
        "world_id": {
          "type": "string",
          "default": "",
          "title": "World override",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "include_cast": {
          "type": "boolean",
          "default": true
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "messages": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "prompt": {
          "type": "string"
        },
        "context": {
          "type": "object"
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "author",
    "name": "Ask the assistant for a proposal",
    "description": "Write a character sheet, a world, or one section of either. The assistant never plays the character and never writes to the library; apply_proposal does that explicitly.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "request": {
          "type": "string",
          "default": "",
          "title": "What to write",
          "maxLength": 24000,
          "x-cy-kind": "MultilineString"
        },
        "target": {
          "type": "string",
          "enum": [
            "appearance",
            "background",
            "canon",
            "dialogues",
            "factions",
            "glossary",
            "history",
            "identity",
            "locations",
            "media",
            "memory",
            "notes",
            "personality",
            "rules",
            "setting",
            "sheet",
            "speech",
            "state",
            "world"
          ],
          "default": "sheet",
          "title": "What to fill"
        },
        "kind": {
          "type": "string",
          "enum": [
            "persona",
            "world"
          ],
          "default": "persona"
        },
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character used as context",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "world_id": {
          "type": "string",
          "default": "",
          "title": "World used as context",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "thread_id": {
          "type": "string",
          "default": "",
          "title": "Discussion used as context",
          "maxLength": 80
        },
        "image": {
          "type": "string",
          "default": "",
          "title": "Reference image read as text first",
          "maxLength": 1000,
          "x-cy-kind": "Image"
        },
        "vision_model": {
          "type": "string",
          "default": "",
          "title": "Vision model used to read it",
          "maxLength": 60
        },
        "language": {
          "type": "string",
          "default": "Francais",
          "title": "Language",
          "maxLength": 60
        },
        "llm_model": {
          "type": "string",
          "default": "",
          "title": "Conversation model",
          "maxLength": 60
        },
        "device": {
          "type": "string",
          "enum": [
            "",
            "cpu",
            "cuda"
          ],
          "default": "",
          "title": "Compute device",
          "description": "Empty keeps the device recorded on the character sheet."
        },
        "temperature": {
          "type": [
            "number",
            "null"
          ],
          "minimum": 0,
          "maximum": 2,
          "default": null
        },
        "response_length": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 16,
          "maximum": 4096,
          "default": null
        },
        "seed": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": -1,
          "maximum": 2147483647,
          "default": null
        },
        "threads": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 1,
          "maximum": 64,
          "default": null
        },
        "keep_loaded": {
          "type": "boolean",
          "default": false,
          "title": "Keep the model in memory between replies"
        }
      },
      "required": [
        "request"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "proposal": {
          "type": [
            "object",
            "array",
            "string"
          ]
        },
        "raw": {
          "type": "string"
        },
        "target": {
          "type": "string"
        },
        "kind": {
          "type": "string"
        },
        "seconds": {
          "type": "number"
        },
        "picture": {
          "type": "object"
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "ramBytes": 1073741824,
      "cpuThreads": 4
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "apply_proposal",
    "name": "Apply a proposal",
    "description": "Merge a proposal into a stored character or world. Only the targeted section is replaced; a new revision is written and the previous one is kept.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "world_id": {
          "type": "string",
          "default": "",
          "title": "World",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "target": {
          "type": "string",
          "enum": [
            "appearance",
            "background",
            "canon",
            "dialogues",
            "factions",
            "glossary",
            "history",
            "identity",
            "locations",
            "media",
            "memory",
            "notes",
            "personality",
            "rules",
            "setting",
            "sheet",
            "speech",
            "state",
            "world"
          ],
          "default": "sheet"
        },
        "kind": {
          "type": "string",
          "enum": [
            "persona",
            "world"
          ],
          "default": "persona"
        },
        "proposal": {
          "type": [
            "object",
            "array",
            "string"
          ],
          "title": "Proposal"
        }
      },
      "required": [
        "proposal"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "document": {
          "type": "object"
        },
        "id": {
          "type": "string"
        },
        "revision": {
          "type": "integer"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "list_personas",
    "name": "List characters",
    "description": "Every stored character, newest change first.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "world_id": {
          "type": "string",
          "default": "",
          "title": "Only this world",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "personas": {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "get_persona",
    "name": "Read a character",
    "description": "The full sheet as stored.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        }
      },
      "required": [
        "persona_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "world": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-world"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New world",
              "title": "World name"
            },
            "summary": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Pitch"
            },
            "genre": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Genre"
            },
            "tone": {
              "type": "string",
              "maxLength": 400,
              "default": "",
              "title": "Tone"
            },
            "era": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Era"
            },
            "setting": {
              "type": "string",
              "maxLength": 8000,
              "default": "",
              "title": "Setting"
            },
            "locations": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Locations",
              "items": {
                "type": "object",
                "title": "Location",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "tags": {
                    "type": "array",
                    "default": [],
                    "title": "Tags",
                    "maxItems": 64,
                    "items": {
                      "type": "string",
                      "maxLength": 60
                    }
                  }
                }
              }
            },
            "factions": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Factions",
              "items": {
                "type": "object",
                "title": "Faction",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "stance": {
                    "type": "string",
                    "maxLength": 400,
                    "default": "",
                    "title": "Stance towards outsiders"
                  }
                }
              }
            },
            "rules": {
              "type": "array",
              "default": [],
              "maxItems": 100,
              "title": "Laws of this world",
              "items": {
                "type": "object",
                "title": "Rule",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "How it works"
                  }
                }
              }
            },
            "history": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Timeline",
              "items": {
                "type": "object",
                "title": "Event",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "when": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "When"
                  },
                  "what": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "What happened"
                  }
                }
              }
            },
            "glossary": {
              "type": "array",
              "default": [],
              "maxItems": 300,
              "title": "Glossary",
              "items": {
                "type": "object",
                "title": "Term",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "term": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Term"
                  },
                  "meaning": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Meaning"
                  }
                }
              }
            },
            "canon": {
              "type": "string",
              "maxLength": 6000,
              "default": "",
              "title": "Canon notes",
              "description": "What must stay true in every scene."
            },
            "forbidden": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Out of bounds",
              "description": "What never happens here, whatever a scene suggests."
            },
            "narration_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House narration style"
            },
            "language": {
              "type": "string",
              "maxLength": 60,
              "default": "Francais",
              "title": "Default language"
            },
            "visual_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House visual style",
              "description": "Merged into image and video descriptions."
            },
            "term_translations": {
              "type": "object",
              "default": {},
              "title": "Translated terms",
              "additionalProperties": {
                "type": "object",
                "additionalProperties": {
                  "type": "object",
                  "additionalProperties": false,
                  "properties": {
                    "text": {
                      "type": "string",
                      "maxLength": 200
                    },
                    "source": {
                      "type": "string",
                      "enum": [
                        "model",
                        "person"
                      ]
                    },
                    "model": {
                      "type": "string",
                      "maxLength": 80
                    },
                    "at": {
                      "type": "string",
                      "maxLength": 40
                    }
                  }
                }
              }
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "create_persona",
    "name": "Create a character",
    "description": "Create a sheet from the supplied fields; everything omitted takes its default.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "name": {
          "type": "string",
          "default": "",
          "title": "Name",
          "maxLength": 120
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "id": {
          "type": "string"
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "save_persona",
    "name": "Save a character",
    "description": "Write a new revision of an existing sheet. The previous revision is kept.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        }
      },
      "required": [
        "persona"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "id": {
          "type": "string"
        },
        "revision": {
          "type": "integer"
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "duplicate_persona",
    "name": "Duplicate a character",
    "description": "Copy a sheet under a new identifier.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "name": {
          "type": "string",
          "default": "",
          "title": "New name",
          "maxLength": 120
        }
      },
      "required": [
        "persona_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "id": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "remove_persona",
    "name": "Remove a character",
    "description": "Move a sheet and its revisions to data/personas/.trash. Nothing is deleted.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        }
      },
      "required": [
        "persona_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "id": {
          "type": "string"
        },
        "trash": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "persona_revisions",
    "name": "List revisions",
    "description": "Past revisions kept next to a sheet.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        }
      },
      "required": [
        "persona_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "revisions": {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "restore_persona",
    "name": "Restore a revision",
    "description": "Bring back a past revision as a new revision, so nothing is lost either way.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "revision": {
          "type": "integer",
          "minimum": 0
        }
      },
      "required": [
        "persona_id",
        "revision"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "revision": {
          "type": "integer"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "list_worlds",
    "name": "List worlds",
    "description": "Every stored world.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {},
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "worlds": {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "get_world",
    "name": "Read a world",
    "description": "The full world document and its cast.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "world_id": {
          "type": "string",
          "default": "",
          "title": "World",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        }
      },
      "required": [
        "world_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "world": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-world"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New world",
              "title": "World name"
            },
            "summary": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Pitch"
            },
            "genre": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Genre"
            },
            "tone": {
              "type": "string",
              "maxLength": 400,
              "default": "",
              "title": "Tone"
            },
            "era": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Era"
            },
            "setting": {
              "type": "string",
              "maxLength": 8000,
              "default": "",
              "title": "Setting"
            },
            "locations": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Locations",
              "items": {
                "type": "object",
                "title": "Location",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "tags": {
                    "type": "array",
                    "default": [],
                    "title": "Tags",
                    "maxItems": 64,
                    "items": {
                      "type": "string",
                      "maxLength": 60
                    }
                  }
                }
              }
            },
            "factions": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Factions",
              "items": {
                "type": "object",
                "title": "Faction",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "stance": {
                    "type": "string",
                    "maxLength": 400,
                    "default": "",
                    "title": "Stance towards outsiders"
                  }
                }
              }
            },
            "rules": {
              "type": "array",
              "default": [],
              "maxItems": 100,
              "title": "Laws of this world",
              "items": {
                "type": "object",
                "title": "Rule",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "How it works"
                  }
                }
              }
            },
            "history": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Timeline",
              "items": {
                "type": "object",
                "title": "Event",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "when": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "When"
                  },
                  "what": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "What happened"
                  }
                }
              }
            },
            "glossary": {
              "type": "array",
              "default": [],
              "maxItems": 300,
              "title": "Glossary",
              "items": {
                "type": "object",
                "title": "Term",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "term": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Term"
                  },
                  "meaning": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Meaning"
                  }
                }
              }
            },
            "canon": {
              "type": "string",
              "maxLength": 6000,
              "default": "",
              "title": "Canon notes",
              "description": "What must stay true in every scene."
            },
            "forbidden": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Out of bounds",
              "description": "What never happens here, whatever a scene suggests."
            },
            "narration_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House narration style"
            },
            "language": {
              "type": "string",
              "maxLength": 60,
              "default": "Francais",
              "title": "Default language"
            },
            "visual_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House visual style",
              "description": "Merged into image and video descriptions."
            },
            "term_translations": {
              "type": "object",
              "default": {},
              "title": "Translated terms",
              "additionalProperties": {
                "type": "object",
                "additionalProperties": {
                  "type": "object",
                  "additionalProperties": false,
                  "properties": {
                    "text": {
                      "type": "string",
                      "maxLength": 200
                    },
                    "source": {
                      "type": "string",
                      "enum": [
                        "model",
                        "person"
                      ]
                    },
                    "model": {
                      "type": "string",
                      "maxLength": 80
                    },
                    "at": {
                      "type": "string",
                      "maxLength": 40
                    }
                  }
                }
              }
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "cast": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "create_world",
    "name": "Create a world",
    "description": "Create a shared lore document.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "world": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-world"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New world",
              "title": "World name"
            },
            "summary": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Pitch"
            },
            "genre": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Genre"
            },
            "tone": {
              "type": "string",
              "maxLength": 400,
              "default": "",
              "title": "Tone"
            },
            "era": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Era"
            },
            "setting": {
              "type": "string",
              "maxLength": 8000,
              "default": "",
              "title": "Setting"
            },
            "locations": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Locations",
              "items": {
                "type": "object",
                "title": "Location",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "tags": {
                    "type": "array",
                    "default": [],
                    "title": "Tags",
                    "maxItems": 64,
                    "items": {
                      "type": "string",
                      "maxLength": 60
                    }
                  }
                }
              }
            },
            "factions": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Factions",
              "items": {
                "type": "object",
                "title": "Faction",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "stance": {
                    "type": "string",
                    "maxLength": 400,
                    "default": "",
                    "title": "Stance towards outsiders"
                  }
                }
              }
            },
            "rules": {
              "type": "array",
              "default": [],
              "maxItems": 100,
              "title": "Laws of this world",
              "items": {
                "type": "object",
                "title": "Rule",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "How it works"
                  }
                }
              }
            },
            "history": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Timeline",
              "items": {
                "type": "object",
                "title": "Event",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "when": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "When"
                  },
                  "what": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "What happened"
                  }
                }
              }
            },
            "glossary": {
              "type": "array",
              "default": [],
              "maxItems": 300,
              "title": "Glossary",
              "items": {
                "type": "object",
                "title": "Term",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "term": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Term"
                  },
                  "meaning": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Meaning"
                  }
                }
              }
            },
            "canon": {
              "type": "string",
              "maxLength": 6000,
              "default": "",
              "title": "Canon notes",
              "description": "What must stay true in every scene."
            },
            "forbidden": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Out of bounds",
              "description": "What never happens here, whatever a scene suggests."
            },
            "narration_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House narration style"
            },
            "language": {
              "type": "string",
              "maxLength": 60,
              "default": "Francais",
              "title": "Default language"
            },
            "visual_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House visual style",
              "description": "Merged into image and video descriptions."
            },
            "term_translations": {
              "type": "object",
              "default": {},
              "title": "Translated terms",
              "additionalProperties": {
                "type": "object",
                "additionalProperties": {
                  "type": "object",
                  "additionalProperties": false,
                  "properties": {
                    "text": {
                      "type": "string",
                      "maxLength": 200
                    },
                    "source": {
                      "type": "string",
                      "enum": [
                        "model",
                        "person"
                      ]
                    },
                    "model": {
                      "type": "string",
                      "maxLength": 80
                    },
                    "at": {
                      "type": "string",
                      "maxLength": 40
                    }
                  }
                }
              }
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "name": {
          "type": "string",
          "default": "",
          "title": "Name",
          "maxLength": 120
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "world": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-world"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New world",
              "title": "World name"
            },
            "summary": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Pitch"
            },
            "genre": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Genre"
            },
            "tone": {
              "type": "string",
              "maxLength": 400,
              "default": "",
              "title": "Tone"
            },
            "era": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Era"
            },
            "setting": {
              "type": "string",
              "maxLength": 8000,
              "default": "",
              "title": "Setting"
            },
            "locations": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Locations",
              "items": {
                "type": "object",
                "title": "Location",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "tags": {
                    "type": "array",
                    "default": [],
                    "title": "Tags",
                    "maxItems": 64,
                    "items": {
                      "type": "string",
                      "maxLength": 60
                    }
                  }
                }
              }
            },
            "factions": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Factions",
              "items": {
                "type": "object",
                "title": "Faction",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "stance": {
                    "type": "string",
                    "maxLength": 400,
                    "default": "",
                    "title": "Stance towards outsiders"
                  }
                }
              }
            },
            "rules": {
              "type": "array",
              "default": [],
              "maxItems": 100,
              "title": "Laws of this world",
              "items": {
                "type": "object",
                "title": "Rule",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "How it works"
                  }
                }
              }
            },
            "history": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Timeline",
              "items": {
                "type": "object",
                "title": "Event",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "when": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "When"
                  },
                  "what": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "What happened"
                  }
                }
              }
            },
            "glossary": {
              "type": "array",
              "default": [],
              "maxItems": 300,
              "title": "Glossary",
              "items": {
                "type": "object",
                "title": "Term",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "term": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Term"
                  },
                  "meaning": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Meaning"
                  }
                }
              }
            },
            "canon": {
              "type": "string",
              "maxLength": 6000,
              "default": "",
              "title": "Canon notes",
              "description": "What must stay true in every scene."
            },
            "forbidden": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Out of bounds",
              "description": "What never happens here, whatever a scene suggests."
            },
            "narration_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House narration style"
            },
            "language": {
              "type": "string",
              "maxLength": 60,
              "default": "Francais",
              "title": "Default language"
            },
            "visual_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House visual style",
              "description": "Merged into image and video descriptions."
            },
            "term_translations": {
              "type": "object",
              "default": {},
              "title": "Translated terms",
              "additionalProperties": {
                "type": "object",
                "additionalProperties": {
                  "type": "object",
                  "additionalProperties": false,
                  "properties": {
                    "text": {
                      "type": "string",
                      "maxLength": 200
                    },
                    "source": {
                      "type": "string",
                      "enum": [
                        "model",
                        "person"
                      ]
                    },
                    "model": {
                      "type": "string",
                      "maxLength": 80
                    },
                    "at": {
                      "type": "string",
                      "maxLength": 40
                    }
                  }
                }
              }
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "id": {
          "type": "string"
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "save_world",
    "name": "Save a world",
    "description": "Write a new revision of a world.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "world": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-world"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New world",
              "title": "World name"
            },
            "summary": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Pitch"
            },
            "genre": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Genre"
            },
            "tone": {
              "type": "string",
              "maxLength": 400,
              "default": "",
              "title": "Tone"
            },
            "era": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Era"
            },
            "setting": {
              "type": "string",
              "maxLength": 8000,
              "default": "",
              "title": "Setting"
            },
            "locations": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Locations",
              "items": {
                "type": "object",
                "title": "Location",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "tags": {
                    "type": "array",
                    "default": [],
                    "title": "Tags",
                    "maxItems": 64,
                    "items": {
                      "type": "string",
                      "maxLength": 60
                    }
                  }
                }
              }
            },
            "factions": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Factions",
              "items": {
                "type": "object",
                "title": "Faction",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "stance": {
                    "type": "string",
                    "maxLength": 400,
                    "default": "",
                    "title": "Stance towards outsiders"
                  }
                }
              }
            },
            "rules": {
              "type": "array",
              "default": [],
              "maxItems": 100,
              "title": "Laws of this world",
              "items": {
                "type": "object",
                "title": "Rule",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "How it works"
                  }
                }
              }
            },
            "history": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Timeline",
              "items": {
                "type": "object",
                "title": "Event",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "when": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "When"
                  },
                  "what": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "What happened"
                  }
                }
              }
            },
            "glossary": {
              "type": "array",
              "default": [],
              "maxItems": 300,
              "title": "Glossary",
              "items": {
                "type": "object",
                "title": "Term",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "term": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Term"
                  },
                  "meaning": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Meaning"
                  }
                }
              }
            },
            "canon": {
              "type": "string",
              "maxLength": 6000,
              "default": "",
              "title": "Canon notes",
              "description": "What must stay true in every scene."
            },
            "forbidden": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Out of bounds",
              "description": "What never happens here, whatever a scene suggests."
            },
            "narration_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House narration style"
            },
            "language": {
              "type": "string",
              "maxLength": 60,
              "default": "Francais",
              "title": "Default language"
            },
            "visual_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House visual style",
              "description": "Merged into image and video descriptions."
            },
            "term_translations": {
              "type": "object",
              "default": {},
              "title": "Translated terms",
              "additionalProperties": {
                "type": "object",
                "additionalProperties": {
                  "type": "object",
                  "additionalProperties": false,
                  "properties": {
                    "text": {
                      "type": "string",
                      "maxLength": 200
                    },
                    "source": {
                      "type": "string",
                      "enum": [
                        "model",
                        "person"
                      ]
                    },
                    "model": {
                      "type": "string",
                      "maxLength": 80
                    },
                    "at": {
                      "type": "string",
                      "maxLength": 40
                    }
                  }
                }
              }
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        }
      },
      "required": [
        "world"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "world": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-world"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New world",
              "title": "World name"
            },
            "summary": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Pitch"
            },
            "genre": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Genre"
            },
            "tone": {
              "type": "string",
              "maxLength": 400,
              "default": "",
              "title": "Tone"
            },
            "era": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Era"
            },
            "setting": {
              "type": "string",
              "maxLength": 8000,
              "default": "",
              "title": "Setting"
            },
            "locations": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Locations",
              "items": {
                "type": "object",
                "title": "Location",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "tags": {
                    "type": "array",
                    "default": [],
                    "title": "Tags",
                    "maxItems": 64,
                    "items": {
                      "type": "string",
                      "maxLength": 60
                    }
                  }
                }
              }
            },
            "factions": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Factions",
              "items": {
                "type": "object",
                "title": "Faction",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "Description"
                  },
                  "stance": {
                    "type": "string",
                    "maxLength": 400,
                    "default": "",
                    "title": "Stance towards outsiders"
                  }
                }
              }
            },
            "rules": {
              "type": "array",
              "default": [],
              "maxItems": 100,
              "title": "Laws of this world",
              "items": {
                "type": "object",
                "title": "Rule",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "How it works"
                  }
                }
              }
            },
            "history": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Timeline",
              "items": {
                "type": "object",
                "title": "Event",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "when": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "When"
                  },
                  "what": {
                    "type": "string",
                    "maxLength": 2000,
                    "default": "",
                    "title": "What happened"
                  }
                }
              }
            },
            "glossary": {
              "type": "array",
              "default": [],
              "maxItems": 300,
              "title": "Glossary",
              "items": {
                "type": "object",
                "title": "Term",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "term": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Term"
                  },
                  "meaning": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Meaning"
                  }
                }
              }
            },
            "canon": {
              "type": "string",
              "maxLength": 6000,
              "default": "",
              "title": "Canon notes",
              "description": "What must stay true in every scene."
            },
            "forbidden": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Out of bounds",
              "description": "What never happens here, whatever a scene suggests."
            },
            "narration_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House narration style"
            },
            "language": {
              "type": "string",
              "maxLength": 60,
              "default": "Francais",
              "title": "Default language"
            },
            "visual_style": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "House visual style",
              "description": "Merged into image and video descriptions."
            },
            "term_translations": {
              "type": "object",
              "default": {},
              "title": "Translated terms",
              "additionalProperties": {
                "type": "object",
                "additionalProperties": {
                  "type": "object",
                  "additionalProperties": false,
                  "properties": {
                    "text": {
                      "type": "string",
                      "maxLength": 200
                    },
                    "source": {
                      "type": "string",
                      "enum": [
                        "model",
                        "person"
                      ]
                    },
                    "model": {
                      "type": "string",
                      "maxLength": 80
                    },
                    "at": {
                      "type": "string",
                      "maxLength": 40
                    }
                  }
                }
              }
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "id": {
          "type": "string"
        },
        "revision": {
          "type": "integer"
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "remove_world",
    "name": "Remove a world",
    "description": "Move a world to data/worlds/.trash. Characters keep their world_id.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "world_id": {
          "type": "string",
          "default": "",
          "title": "World",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        }
      },
      "required": [
        "world_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "id": {
          "type": "string"
        },
        "trash": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "set_relation",
    "name": "Set a relationship",
    "description": "Create or update how one character feels about another, optionally writing the mirror bond on the other sheet as well.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "relation": {
          "type": "object",
          "title": "Relationship",
          "default": {},
          "additionalProperties": false,
          "properties": {
            "persona_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Other character"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Name as known",
              "description": "Kept so an exported sheet still reads when the other persona is absent."
            },
            "type": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Kind of bond",
              "description": "sibling, rival, mentor, lover, employer..."
            },
            "label": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "How this character names them"
            },
            "sentiment": {
              "type": "number",
              "minimum": -1.0,
              "maximum": 1.0,
              "default": 0.0,
              "description": "-1 hostile, 0 neutral, 1 devoted."
            },
            "trust": {
              "type": "number",
              "minimum": 0.0,
              "maximum": 1.0,
              "default": 0.5
            },
            "history": {
              "type": "string",
              "maxLength": 3000,
              "default": "",
              "title": "Shared history"
            },
            "tension": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "Current tension"
            },
            "secret": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "Kept from them"
            },
            "known": {
              "type": "boolean",
              "default": true,
              "title": "They have met",
              "description": "False for a one-sided or rumoured bond."
            }
          }
        },
        "reciprocal": {
          "type": "object",
          "title": "Mirror bond",
          "additionalProperties": false,
          "properties": {
            "persona_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Other character"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Name as known",
              "description": "Kept so an exported sheet still reads when the other persona is absent."
            },
            "type": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Kind of bond",
              "description": "sibling, rival, mentor, lover, employer..."
            },
            "label": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "How this character names them"
            },
            "sentiment": {
              "type": "number",
              "minimum": -1.0,
              "maximum": 1.0,
              "default": 0.0,
              "description": "-1 hostile, 0 neutral, 1 devoted."
            },
            "trust": {
              "type": "number",
              "minimum": 0.0,
              "maximum": 1.0,
              "default": 0.5
            },
            "history": {
              "type": "string",
              "maxLength": 3000,
              "default": "",
              "title": "Shared history"
            },
            "tension": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "Current tension"
            },
            "secret": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "Kept from them"
            },
            "known": {
              "type": "boolean",
              "default": true,
              "title": "They have met",
              "description": "False for a one-sided or rumoured bond."
            }
          },
          "description": "Written on the other sheet when supplied."
        },
        "mirror": {
          "type": "boolean",
          "default": false,
          "title": "Also write the mirror bond"
        }
      },
      "required": [
        "persona_id",
        "relation"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "drop_relation",
    "name": "Remove a relationship",
    "description": "Forget a bond, optionally on both sheets.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "target_id": {
          "type": "string",
          "default": "",
          "title": "Other character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "both": {
          "type": "boolean",
          "default": false
        }
      },
      "required": [
        "persona_id",
        "target_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "remember",
    "name": "Update memory and state",
    "description": "Apply facts, episodes and current state to a character. Memory is always explicit: nothing is harvested from a conversation without this call.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "facts": {
          "type": "array",
          "default": [],
          "maxItems": 64,
          "items": {
            "type": "string",
            "maxLength": 500
          },
          "title": "Facts to add"
        },
        "episodes": {
          "type": "array",
          "default": [],
          "maxItems": 64,
          "items": {
            "type": "object"
          },
          "title": "Episodes to add"
        },
        "state": {
          "type": "object",
          "title": "State changes",
          "additionalProperties": false,
          "properties": {
            "scenario": {
              "type": "string",
              "maxLength": 4000,
              "title": "Scene in progress"
            },
            "location": {
              "type": "string",
              "maxLength": 400,
              "title": "Location"
            },
            "time": {
              "type": "string",
              "maxLength": 300,
              "title": "Time and date in fiction"
            },
            "mood": {
              "type": "string",
              "maxLength": 300,
              "title": "Mood"
            },
            "energy": {
              "type": "string",
              "maxLength": 300,
              "title": "Physical condition"
            },
            "outfit_now": {
              "type": "string",
              "maxLength": 600,
              "title": "Currently wearing"
            },
            "goals": {
              "type": "array",
              "title": "Immediate goals",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 300
              }
            },
            "tensions": {
              "type": "array",
              "title": "Open tensions",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 300
              }
            },
            "updated": {
              "type": "string",
              "maxLength": 40,
              "title": "Last updated"
            }
          },
          "description": "What changes as the story advances."
        },
        "replace_facts": {
          "type": "boolean",
          "default": false,
          "title": "Replace the fact list instead of appending"
        }
      },
      "required": [
        "persona_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "added": {
          "type": "integer"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "export_personas",
    "name": "Export characters",
    "description": "Write a self-contained bundle: the sheets, their world, their voice descriptors, and optionally the reference recordings as a .zip and the scenes played with them. An imported scene follows its character under a new identifier.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_ids": {
          "type": "array",
          "default": [],
          "maxItems": 100,
          "items": {
            "type": "string",
            "maxLength": 80
          },
          "title": "Characters"
        },
        "destination": {
          "type": "string",
          "default": "",
          "title": "Destination file",
          "maxLength": 1000,
          "x-cy-kind": "File"
        },
        "include_world": {
          "type": "boolean",
          "default": true
        },
        "include_voice": {
          "type": "boolean",
          "default": true
        },
        "include_audio": {
          "type": "boolean",
          "default": false,
          "title": "Bundle the reference recordings (produces a .zip)"
        },
        "include_images": {
          "type": "boolean",
          "default": true,
          "title": "Bundle the reference photographs (produces a .zip)"
        },
        "include_sessions": {
          "type": "boolean",
          "default": false,
          "title": "Bundle the scenes played with them (words, not takes)"
        }
      },
      "required": [
        "persona_ids"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "file": {
          "type": "string"
        },
        "personas": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "worlds": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "voices": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "bundledAudio": {
          "type": "integer"
        },
        "bundledImages": {
          "type": "integer"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "filesystemExternal"
    ],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "list_examples",
    "name": "List the example worlds",
    "description": "The example worlds shipped with the Tool — epic fantasy, science fiction, cyberpunk, gothic horror, post-apocalypse, gentle fantasy — each a bundle of a world and its cast. Import one with import_personas and the file given here; an import is a copy, and an existing identifier is never overwritten.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {},
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "examples": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "id": {
                "type": "string"
              },
              "file": {
                "type": "string"
              },
              "world": {
                "type": "string"
              },
              "worldId": {
                "type": "string"
              },
              "genre": {
                "type": "string"
              },
              "tone": {
                "type": "string"
              },
              "summary": {
                "type": "string"
              },
              "imported": {
                "type": "boolean"
              },
              "scenes": {
                "type": "array",
                "items": {
                  "type": "object"
                }
              },
              "characters": {
                "type": "array",
                "items": {
                  "type": "object"
                }
              }
            }
          }
        },
        "folder": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "import_personas",
    "name": "Import characters",
    "description": "Read a bundle, a single sheet or a single world. Existing identifiers are never overwritten: a clash produces a new identifier unless rename is off.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "file": {
          "type": "string",
          "default": "",
          "title": "Bundle file",
          "maxLength": 1000,
          "x-cy-kind": "File"
        },
        "rename": {
          "type": "boolean",
          "default": true,
          "title": "Rename on clash instead of failing"
        }
      },
      "required": [
        "file"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "personas": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "worlds": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "voices": {
          "type": "array",
          "items": {
            "type": "string"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "filesystemExternal"
    ],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "list_sessions",
    "name": "List sessions",
    "description": "Saved conversations, newest first.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "sessions": {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "get_session",
    "name": "Read a session",
    "description": "A saved conversation with its scene directives.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "session_id": {
          "type": "string",
          "default": "",
          "title": "Session",
          "maxLength": 80
        }
      },
      "required": [
        "persona_id",
        "session_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "session": {
          "type": "object"
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "new_session",
    "name": "Start a session",
    "description": "Open a fresh conversation for a character.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "title": {
          "type": "string",
          "default": "",
          "title": "Title",
          "maxLength": 200
        }
      },
      "required": [
        "persona_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "session": {
          "type": "object"
        },
        "id": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "remove_session",
    "name": "Remove a session",
    "description": "Move a conversation to .trash next to the other sessions of that character.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "session_id": {
          "type": "string",
          "default": "",
          "title": "Session",
          "maxLength": 80
        }
      },
      "required": [
        "persona_id",
        "session_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "id": {
          "type": "string"
        },
        "trash": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "translate",
    "name": "Translate a scene",
    "description": "Translate a stored scene, or a single text, with a language model of your choice. The translation is written beside each turn — the original is never changed — so a scene can carry several languages. Delivery marks such as [ton: ...] or [pause: 400ms] are masked before translation and put back afterwards; any the model loses are reported. The answer is constrained to one string per turn. Every request carries the context the words need, never translated itself: the world (genre, tone, setting, the places, factions and terms mentioned first), who speaks and how, where the scene stands, the lines just before in their original words, and your own note in context. A text given together with session_id is translated in the light of that scene, and nothing is stored. The places, factions and terms of the world read the same in every translation: each is rendered once per language, recorded in the world (term_translations; see translation_terms), required in every request, and a line that drops one is asked again once — termsMissed reports what still does.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "session_id": {
          "type": "string",
          "default": "",
          "title": "Session",
          "maxLength": 80
        },
        "text": {
          "type": "string",
          "default": "",
          "title": "Text to translate instead of a session",
          "maxLength": 24000,
          "x-cy-kind": "MultilineString"
        },
        "world_id": {
          "type": "string",
          "default": "",
          "title": "World",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$",
          "description": "The world of a text given without a character; a character brings its own."
        },
        "context": {
          "type": "string",
          "default": "",
          "title": "Note for the translator",
          "maxLength": 2000,
          "x-cy-kind": "MultilineString"
        },
        "keep_terms": {
          "type": "boolean",
          "default": true,
          "title": "Record how new terms of the world are rendered",
          "description": "The places, factions and glossary terms a text mentions are rendered once per language and recorded in the world, so every later translation says them the same way. Off: rendered for this request only."
        },
        "target_language": {
          "type": "string",
          "enum": [
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ],
          "title": "Translate into"
        },
        "source_language": {
          "type": "string",
          "enum": [
            "",
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ],
          "default": "",
          "title": "Written in",
          "description": "Empty uses the character's spoken language."
        },
        "turns": {
          "type": "array",
          "default": [],
          "maxItems": 2000,
          "title": "Only these turns",
          "items": {
            "type": "integer",
            "minimum": 0
          }
        },
        "roles": {
          "type": "string",
          "enum": [
            "all",
            "assistant"
          ],
          "default": "all",
          "title": "Which lines",
          "description": "all: both sides of the scene. assistant: the character only."
        },
        "overwrite": {
          "type": "boolean",
          "default": false,
          "title": "Translate again lines that already have this language"
        },
        "save": {
          "type": "boolean",
          "default": true,
          "title": "Store the translation in the session"
        },
        "llm_model": {
          "type": "string",
          "default": "",
          "title": "Translation model",
          "maxLength": 60
        },
        "device": {
          "type": "string",
          "enum": [
            "",
            "cpu",
            "cuda"
          ],
          "default": "",
          "title": "Compute device",
          "description": "Empty keeps the device recorded on the character sheet."
        },
        "temperature": {
          "type": [
            "number",
            "null"
          ],
          "minimum": 0,
          "maximum": 2,
          "default": null,
          "description": "Empty uses 0.2: a translation is not a place for invention."
        },
        "seed": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": -1,
          "maximum": 2147483647,
          "default": null
        },
        "threads": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 1,
          "maximum": 64,
          "default": null
        },
        "keep_loaded": {
          "type": "boolean",
          "default": false,
          "title": "Keep the model in memory between replies"
        }
      },
      "required": [
        "target_language"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "language": {
          "type": "string"
        },
        "source": {
          "type": "string"
        },
        "model": {
          "type": "string"
        },
        "device": {
          "type": "string"
        },
        "translations": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "turn": {
                "type": [
                  "integer",
                  "null"
                ]
              },
              "role": {
                "type": "string"
              },
              "original": {
                "type": "string"
              },
              "text": {
                "type": "string"
              },
              "marksLost": {
                "type": "array",
                "items": {
                  "type": "string"
                }
              }
            }
          }
        },
        "skipped": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "text": {
          "type": "string"
        },
        "seconds": {
          "type": "number"
        },
        "saved": {
          "type": "boolean"
        },
        "sessionId": {
          "type": "string"
        },
        "marksLost": {
          "type": "integer"
        },
        "file": {
          "type": "string"
        },
        "worldId": {
          "type": "string"
        },
        "terms": {
          "type": "object"
        },
        "termsLearned": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "termsRejected": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "termsRetried": {
          "type": "integer"
        },
        "termsMissed": {
          "type": "integer"
        },
        "context": {
          "type": "boolean"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "ramBytes": 1073741824,
      "cpuThreads": 4
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "speak_turn",
    "name": "Speak a line of a scene",
    "description": "Speak one of the character's stored lines, in the scene's own language or in one of its translations, with the voice the sheet configures for that language. The take is kept with the session (data/sessions/<character>/audio/) and recorded on the turn.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "session_id": {
          "type": "string",
          "default": "",
          "title": "Session",
          "maxLength": 80
        },
        "turn": {
          "type": "integer",
          "minimum": 0,
          "title": "Line number in the session"
        },
        "language": {
          "type": "string",
          "enum": [
            "",
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ],
          "default": "",
          "title": "Language spoken",
          "description": "Empty speaks in the character's own language. Another language uses the sheet's entry for it under voice.languages: the same voice with or without its accent, another stable voice, an invented voice or a preset speaker."
        },
        "keep": {
          "type": "boolean",
          "default": true,
          "title": "Keep the take with the scene"
        },
        "model": {
          "type": "string",
          "default": "",
          "title": "Voice model variant",
          "maxLength": 60
        },
        "device": {
          "type": "string",
          "enum": [
            "cuda",
            "cpu"
          ],
          "default": "cuda"
        },
        "seed": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": -1,
          "maximum": 2147483647,
          "default": null
        },
        "delivery": {
          "type": "string",
          "enum": [
            "",
            "paragraphs",
            "segments",
            "complete"
          ],
          "default": ""
        }
      },
      "required": [
        "persona_id",
        "session_id",
        "turn"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "file": {
          "type": "string"
        },
        "workspaceFile": {
          "type": "string"
        },
        "mimeType": {
          "type": "string"
        },
        "durationSeconds": {
          "type": "number"
        },
        "sampleRate": {
          "type": "integer"
        },
        "turn": {
          "type": "integer"
        },
        "text": {
          "type": "string"
        },
        "language": {
          "type": "string"
        },
        "voicePlan": {
          "type": "object",
          "title": "Voice really used",
          "properties": {
            "language": {
              "type": "string"
            },
            "native": {
              "type": "string"
            },
            "configured": {
              "type": "boolean"
            },
            "source": {
              "type": "string"
            },
            "accent": {
              "type": "string"
            },
            "voice_id": {
              "type": "string"
            },
            "speaker": {
              "type": "string"
            },
            "mode": {
              "type": "string"
            }
          }
        },
        "mode": {
          "type": "string"
        },
        "model": {
          "type": "string"
        },
        "note": {
          "type": "string"
        },
        "generationSeconds": {
          "type": "number"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "ramBytes": 8589934592,
      "vramBytes": {
        "auto": 6442450944
      }
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "choose_take",
    "name": "Choose the take a line plays",
    "description": "Every take of a line is kept (audio.takes, oldest first); audio itself describes the one the line plays. This chooses another one — take is its position in audio.takes, from 0.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "session_id": {
          "type": "string",
          "default": "",
          "title": "Session",
          "maxLength": 80
        },
        "turn": {
          "type": "integer",
          "minimum": 0,
          "title": "Line number in the session"
        },
        "language": {
          "type": "string",
          "enum": [
            "",
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ],
          "default": "",
          "title": "Language spoken",
          "description": "Empty speaks in the character's own language. Another language uses the sheet's entry for it under voice.languages: the same voice with or without its accent, another stable voice, an invented voice or a preset speaker."
        },
        "take": {
          "type": "integer",
          "minimum": 0,
          "title": "Take, from 0 (oldest)"
        }
      },
      "required": [
        "persona_id",
        "session_id",
        "turn",
        "take"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "audio": {
          "type": [
            "object",
            "null"
          ]
        },
        "takes": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "chosen": {
          "type": "integer"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false,
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "remove_take",
    "name": "Put a take in the trash",
    "description": "Move one take of a line to the trash beside the scene's takes (data/sessions/<character>/audio/<session>/.trash); nothing is deleted. When it was the take the line plays, the latest take left is played instead.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "session_id": {
          "type": "string",
          "default": "",
          "title": "Session",
          "maxLength": 80
        },
        "turn": {
          "type": "integer",
          "minimum": 0,
          "title": "Line number in the session"
        },
        "language": {
          "type": "string",
          "enum": [
            "",
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ],
          "default": "",
          "title": "Language spoken",
          "description": "Empty speaks in the character's own language. Another language uses the sheet's entry for it under voice.languages: the same voice with or without its accent, another stable voice, an invented voice or a preset speaker."
        },
        "take": {
          "type": "integer",
          "minimum": 0,
          "title": "Take, from 0 (oldest)"
        }
      },
      "required": [
        "persona_id",
        "session_id",
        "turn",
        "take"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "audio": {
          "type": [
            "object",
            "null"
          ]
        },
        "takes": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "chosen": {
          "type": "integer"
        },
        "trash": {
          "type": "string"
        },
        "left": {
          "type": "integer"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false,
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "speak_batch",
    "name": "Speak a batch of lines",
    "description": "Speak a list of lines — who says what — into a new task folder of data/batches. The list is sent inline: text holds a script (\"Name: line\", or \"ID | Name: line\"), a CSV or a JSON list (format auto recognises them), or items gives the lines as objects. Every line gets an id — its own, or its number — and its take is named after it. The folder holds the list as given (source.*), the batch as understood (lot.json), one WAV per line in voix/, and resultats.json / resultats.csv. The lines are generated many at a time in one copy of the voice model; with batch_size 0 the number follows the free VRAM, and a batch that does not fit is halved and tried again, so a large GPU is used to the full. A speaker is found by identifier, name, alias or a part of its name no other character has; voice names a stable voice instead, or on top of the character. A line that cannot be spoken is reported and the batch goes on. dry_run checks the list — speakers, voices, languages — before paying for it. resume continues an earlier task without generating its finished lines again. To read the list or bring characters from files on disk, use speak_batch_file.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "text": {
          "type": "string",
          "default": "",
          "title": "Script",
          "maxLength": 400000,
          "x-cy-kind": "MultilineString"
        },
        "format": {
          "type": "string",
          "enum": [
            "auto",
            "script",
            "csv",
            "json"
          ],
          "default": "auto",
          "title": "What text holds"
        },
        "items": {
          "type": "array",
          "maxItems": 5000,
          "title": "Lines",
          "items": {
            "type": "object",
            "additionalProperties": false,
            "properties": {
              "id": {
                "type": "string",
                "default": "",
                "title": "Line id",
                "maxLength": 120
              },
              "character": {
                "type": "string",
                "default": "",
                "title": "Character",
                "maxLength": 120
              },
              "voice": {
                "type": "string",
                "default": "",
                "title": "Stable voice",
                "maxLength": 120
              },
              "text": {
                "type": "string",
                "default": "",
                "title": "Line",
                "maxLength": 4000,
                "x-cy-kind": "MultilineString"
              },
              "language": {
                "type": "string",
                "enum": [
                  "",
                  "French",
                  "English",
                  "Spanish",
                  "German",
                  "Italian",
                  "Portuguese",
                  "Russian",
                  "Chinese",
                  "Japanese",
                  "Korean"
                ]
              },
              "file": {
                "type": "string",
                "default": "",
                "title": "File name",
                "maxLength": 120
              }
            },
            "required": [
              "text"
            ]
          }
        },
        "resume": {
          "type": "string",
          "default": "",
          "title": "Task to resume",
          "maxLength": 200
        },
        "name": {
          "type": "string",
          "default": "",
          "title": "Batch name",
          "maxLength": 80
        },
        "language": {
          "type": "string",
          "enum": [
            "",
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ],
          "default": "",
          "title": "Language spoken",
          "description": "For every line that does not give its own. Empty speaks each character in its own language."
        },
        "device": {
          "type": "string",
          "enum": [
            "cuda",
            "cpu"
          ],
          "default": "cuda"
        },
        "batch_size": {
          "type": "integer",
          "minimum": 0,
          "maximum": 64,
          "default": 0,
          "title": "Lines at a time",
          "description": "0 sizes the batches to the free VRAM."
        },
        "seed": {
          "type": "integer",
          "minimum": 0,
          "maximum": 2147483647,
          "default": 42
        },
        "precision": {
          "type": "string",
          "enum": [
            "auto",
            "bfloat16",
            "float16",
            "float32"
          ],
          "default": "auto",
          "title": "Precision of the voice model",
          "description": "auto: bfloat16 on cards that compute it natively (A100, L4, RTX 30/40), float16 on older ones (T4), float32 on the CPU."
        },
        "dry_run": {
          "type": "boolean",
          "default": false,
          "title": "Check only",
          "description": "Read the list and say who would speak each line with which voice. Generates nothing, makes no folder, needs no GPU."
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "batch": {
          "type": "string"
        },
        "folder": {
          "type": "string"
        },
        "lines": {
          "type": "integer"
        },
        "done": {
          "type": "integer"
        },
        "failed": {
          "type": "integer"
        },
        "skipped": {
          "type": "integer"
        },
        "results": {
          "type": "string"
        },
        "dryRun": {
          "type": "boolean"
        },
        "ready": {
          "type": "integer"
        },
        "preview": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "groups": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "mode": {
                "type": "string"
              },
              "model": {
                "type": "string"
              },
              "lines": {
                "type": "integer"
              },
              "batchSize": {
                "type": "integer"
              },
              "firstBatchSize": {
                "type": "integer"
              },
              "calls": {
                "type": "integer"
              },
              "memoryRetries": {
                "type": "integer"
              },
              "passages": {
                "type": "integer"
              },
              "generationSeconds": {
                "type": "number"
              },
              "vramPeakBytes": {
                "type": [
                  "integer",
                  "null"
                ]
              },
              "freeVramBytes": {
                "type": [
                  "integer",
                  "null"
                ]
              },
              "gpuName": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "batchSizes": {
                "type": [
                  "array",
                  "null"
                ],
                "items": {
                  "type": "integer"
                }
              },
              "perPassageBytes": {
                "type": [
                  "integer",
                  "null"
                ]
              },
              "limitBytes": {
                "type": [
                  "integer",
                  "null"
                ]
              },
              "precision": {
                "type": [
                  "string",
                  "null"
                ]
              }
            }
          }
        },
        "errors": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "index": {
                "type": "integer"
              },
              "id": {
                "type": "string"
              },
              "error": {
                "type": "string"
              }
            }
          }
        },
        "personas": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "id": {
                "type": "string"
              },
              "name": {
                "type": "string"
              }
            }
          }
        },
        "problems": {
          "type": "array",
          "items": {
            "type": "string"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "ramBytes": 8589934592,
      "vramBytes": {
        "auto": 6442450944
      }
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "speak_batch_file",
    "name": "Speak a batch task from files",
    "description": "speak_batch, with files: the list read from file (a script .txt, a CSV .csv/.tsv or a JSON list .json; text or items still work), and personas, the characters the task brings — bundles exported by PersonaRP with their recordings (sheet, world, stable voices, the per-language ones included). They are copied into the task folder (personnages/) and never into the library, and are looked up before the library; use_library false keeps the task to its own characters. The folder holds the list as given (source.*), the batch as understood (lot.json), one WAV per line in voix/, and resultats.json / resultats.csv. The lines are generated many at a time in one copy of the voice model; with batch_size 0 the number follows the free VRAM, and a batch that does not fit is halved and tried again, so a large GPU is used to the full. A speaker is found by identifier, name, alias or a part of its name no other character has; voice names a stable voice instead, or on top of the character. A line that cannot be spoken is reported and the batch goes on. dry_run checks the list — speakers, voices, languages — before paying for it.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "file": {
          "type": "string",
          "default": "",
          "title": "Batch file",
          "maxLength": 1000,
          "x-cy-kind": "File"
        },
        "personas": {
          "type": "array",
          "maxItems": 64,
          "title": "Characters of the task",
          "items": {
            "type": "string",
            "default": "",
            "title": "Character bundle",
            "maxLength": 1000,
            "x-cy-kind": "File"
          }
        },
        "use_library": {
          "type": "boolean",
          "default": true,
          "title": "Also look in the library",
          "description": "Off: only the characters and voices the task brought."
        },
        "text": {
          "type": "string",
          "default": "",
          "title": "Script",
          "maxLength": 400000,
          "x-cy-kind": "MultilineString"
        },
        "format": {
          "type": "string",
          "enum": [
            "auto",
            "script",
            "csv",
            "json"
          ],
          "default": "auto",
          "title": "What text holds"
        },
        "items": {
          "type": "array",
          "maxItems": 5000,
          "title": "Lines",
          "items": {
            "type": "object",
            "additionalProperties": false,
            "properties": {
              "id": {
                "type": "string",
                "default": "",
                "title": "Line id",
                "maxLength": 120
              },
              "character": {
                "type": "string",
                "default": "",
                "title": "Character",
                "maxLength": 120
              },
              "voice": {
                "type": "string",
                "default": "",
                "title": "Stable voice",
                "maxLength": 120
              },
              "text": {
                "type": "string",
                "default": "",
                "title": "Line",
                "maxLength": 4000,
                "x-cy-kind": "MultilineString"
              },
              "language": {
                "type": "string",
                "enum": [
                  "",
                  "French",
                  "English",
                  "Spanish",
                  "German",
                  "Italian",
                  "Portuguese",
                  "Russian",
                  "Chinese",
                  "Japanese",
                  "Korean"
                ]
              },
              "file": {
                "type": "string",
                "default": "",
                "title": "File name",
                "maxLength": 120
              }
            },
            "required": [
              "text"
            ]
          }
        },
        "name": {
          "type": "string",
          "default": "",
          "title": "Batch name",
          "maxLength": 80
        },
        "language": {
          "type": "string",
          "enum": [
            "",
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ],
          "default": "",
          "title": "Language spoken",
          "description": "For every line that does not give its own. Empty speaks each character in its own language."
        },
        "device": {
          "type": "string",
          "enum": [
            "cuda",
            "cpu"
          ],
          "default": "cuda"
        },
        "batch_size": {
          "type": "integer",
          "minimum": 0,
          "maximum": 64,
          "default": 0,
          "title": "Lines at a time",
          "description": "0 sizes the batches to the free VRAM."
        },
        "seed": {
          "type": "integer",
          "minimum": 0,
          "maximum": 2147483647,
          "default": 42
        },
        "precision": {
          "type": "string",
          "enum": [
            "auto",
            "bfloat16",
            "float16",
            "float32"
          ],
          "default": "auto",
          "title": "Precision of the voice model",
          "description": "auto: bfloat16 on cards that compute it natively (A100, L4, RTX 30/40), float16 on older ones (T4), float32 on the CPU."
        },
        "dry_run": {
          "type": "boolean",
          "default": false,
          "title": "Check only",
          "description": "Read the list and say who would speak each line with which voice. Generates nothing, makes no folder, needs no GPU."
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "batch": {
          "type": "string"
        },
        "folder": {
          "type": "string"
        },
        "lines": {
          "type": "integer"
        },
        "done": {
          "type": "integer"
        },
        "failed": {
          "type": "integer"
        },
        "skipped": {
          "type": "integer"
        },
        "results": {
          "type": "string"
        },
        "dryRun": {
          "type": "boolean"
        },
        "ready": {
          "type": "integer"
        },
        "preview": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "groups": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "mode": {
                "type": "string"
              },
              "model": {
                "type": "string"
              },
              "lines": {
                "type": "integer"
              },
              "batchSize": {
                "type": "integer"
              },
              "firstBatchSize": {
                "type": "integer"
              },
              "calls": {
                "type": "integer"
              },
              "memoryRetries": {
                "type": "integer"
              },
              "passages": {
                "type": "integer"
              },
              "generationSeconds": {
                "type": "number"
              },
              "vramPeakBytes": {
                "type": [
                  "integer",
                  "null"
                ]
              },
              "freeVramBytes": {
                "type": [
                  "integer",
                  "null"
                ]
              },
              "gpuName": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "batchSizes": {
                "type": [
                  "array",
                  "null"
                ],
                "items": {
                  "type": "integer"
                }
              },
              "perPassageBytes": {
                "type": [
                  "integer",
                  "null"
                ]
              },
              "limitBytes": {
                "type": [
                  "integer",
                  "null"
                ]
              },
              "precision": {
                "type": [
                  "string",
                  "null"
                ]
              }
            }
          }
        },
        "errors": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "index": {
                "type": "integer"
              },
              "id": {
                "type": "string"
              },
              "error": {
                "type": "string"
              }
            }
          }
        },
        "personas": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "id": {
                "type": "string"
              },
              "name": {
                "type": "string"
              }
            }
          }
        },
        "problems": {
          "type": "array",
          "items": {
            "type": "string"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "filesystemExternal"
    ],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "ramBytes": 8589934592,
      "vramBytes": {
        "auto": 6442450944
      }
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "comfyui_nodes_status",
    "name": "Find ComfyUI and the PersonaRP nodes",
    "description": "The ComfyUI installations found on this machine (Comfy Desktop), plus comfyui_path when given, each with whether the PersonaRP nodes are installed and up to date.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "comfyui_path": {
          "type": "string",
          "default": "",
          "title": "ComfyUI folder",
          "maxLength": 1000
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "comfyui": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "nodes": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "packDigest": {
          "type": "string"
        },
        "toolRoot": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "install_comfyui_nodes",
    "name": "Install the PersonaRP nodes into ComfyUI",
    "description": "Copy the PersonaRP nodes into the custom_nodes folder of a ComfyUI (its folder, its base directory or custom_nodes itself) with a config.json naming this Tool. The nodes use the Tool through its local API — they start it on port `port` when it does not answer and auto_start is on — and never import it. Installing again replaces the copy; nothing else in ComfyUI is touched. Restart ComfyUI to load them.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "comfyui_path": {
          "type": "string",
          "default": "",
          "title": "ComfyUI folder",
          "maxLength": 1000
        },
        "port": {
          "type": "integer",
          "minimum": 1024,
          "maximum": 65535,
          "default": 8791,
          "title": "Port of the local API"
        },
        "auto_start": {
          "type": "boolean",
          "default": true,
          "title": "ComfyUI starts the Tool when it does not answer"
        }
      },
      "required": [
        "comfyui_path"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "folder": {
          "type": "string"
        },
        "files": {
          "type": "integer"
        },
        "packDigest": {
          "type": "string"
        },
        "toolRoot": {
          "type": "string"
        },
        "port": {
          "type": "integer"
        },
        "nodes": {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "filesystemExternal"
    ],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "list_batches",
    "name": "List the voice batches",
    "description": "Every batch folder in data/batches, newest first, with how many of its lines are done.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {},
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "folder": {
          "type": "string"
        },
        "batches": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "id": {
                "type": "string"
              },
              "name": {
                "type": "string"
              },
              "created": {
                "type": "string"
              },
              "folder": {
                "type": "string"
              },
              "lines": {
                "type": "integer"
              },
              "done": {
                "type": "integer"
              },
              "failed": {
                "type": "integer"
              },
              "complete": {
                "type": "boolean"
              }
            }
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "translation_terms",
    "name": "Read how the terms of a world are translated",
    "description": "The places, factions and glossary terms of a world, each with its rendering in a language, where it comes from (model or person) and which model rendered it.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "world_id": {
          "type": "string",
          "default": "",
          "title": "World",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "language": {
          "type": "string",
          "enum": [
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ]
        }
      },
      "required": [
        "world_id",
        "language"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "worldId": {
          "type": "string"
        },
        "language": {
          "type": "string"
        },
        "terms": {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "set_term_translations",
    "name": "Fix how terms of a world are translated",
    "description": "Set the rendering of terms in a language. A rendering set here is never replaced by the model; an empty text forgets it, so the next translation renders it again.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "world_id": {
          "type": "string",
          "default": "",
          "title": "World",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "language": {
          "type": "string",
          "enum": [
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ]
        },
        "terms": {
          "type": "array",
          "maxItems": 500,
          "items": {
            "type": "object",
            "additionalProperties": false,
            "properties": {
              "term": {
                "type": "string",
                "default": "",
                "title": "Term",
                "maxLength": 120
              },
              "text": {
                "type": "string",
                "default": "",
                "title": "Rendering",
                "maxLength": 200
              }
            },
            "required": [
              "term"
            ]
          }
        }
      },
      "required": [
        "world_id",
        "language",
        "terms"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "worldId": {
          "type": "string"
        },
        "language": {
          "type": "string"
        },
        "changed": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "revision": {
          "type": "integer"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "scene_prompts",
    "name": "Build prompts from a scene directive",
    "description": "Turn a directive into ready-to-use image and video prompts, filling anything the model left empty from the character sheet and the world. Renders nothing.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "scene": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "kind": {
              "type": "string",
              "default": "cy.persona.scene"
            },
            "version": {
              "type": "integer",
              "default": 1
            },
            "persona_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Persona"
            },
            "persona_name": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Character"
            },
            "beat": {
              "type": "string",
              "maxLength": 200,
              "default": "",
              "title": "Beat",
              "description": "One line naming the moment."
            },
            "appearance": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Appearance in this shot"
            },
            "pose": {
              "type": "string",
              "maxLength": 800,
              "default": "",
              "title": "Pose"
            },
            "expression": {
              "type": "string",
              "maxLength": 600,
              "default": "",
              "title": "Expression"
            },
            "action": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Action"
            },
            "motion": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Movement",
              "items": {
                "type": "object",
                "title": "Movement beat",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "at": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 600.0,
                    "default": 0.0
                  },
                  "action": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Action"
                  }
                }
              }
            },
            "camera": {
              "type": "object",
              "title": "Camera",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "shot": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Shot"
                },
                "angle": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Angle"
                },
                "lens": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Lens"
                },
                "movement": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Movement"
                }
              }
            },
            "setting": {
              "type": "object",
              "title": "Setting",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "location": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Time of day"
                },
                "weather": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "",
                  "title": "Weather"
                },
                "lighting": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Lighting"
                },
                "background": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Background"
                }
              }
            },
            "mood": {
              "type": "string",
              "maxLength": 300,
              "default": "",
              "title": "Mood"
            },
            "duration_seconds": {
              "type": "number",
              "minimum": 0.0,
              "maximum": 600.0,
              "default": 0.0
            },
            "aspect_ratio": {
              "type": "string",
              "maxLength": 20,
              "default": "",
              "title": "Aspect ratio"
            },
            "image_prompt": {
              "type": "string",
              "maxLength": 3000,
              "default": "",
              "title": "Image prompt"
            },
            "video_prompt": {
              "type": "string",
              "maxLength": 3000,
              "default": "",
              "title": "Video prompt"
            },
            "negative_prompt": {
              "type": "string",
              "maxLength": 1500,
              "default": "",
              "title": "Negative prompt"
            },
            "renderings": {
              "type": "object",
              "default": {},
              "title": "Tool-specific forms",
              "additionalProperties": {
                "type": [
                  "object",
                  "array",
                  "string"
                ]
              }
            }
          }
        },
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "world_id": {
          "type": "string",
          "default": "",
          "title": "World",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "targets": {
          "type": "array",
          "default": [],
          "maxItems": 16,
          "items": {
            "type": "string",
            "maxLength": 60
          },
          "title": "Extra named forms to keep from the directive"
        }
      },
      "required": [
        "scene"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "image_prompt": {
          "type": "string"
        },
        "video_prompt": {
          "type": "string"
        },
        "negative_prompt": {
          "type": "string"
        },
        "renderings": {
          "type": "object"
        },
        "summary": {
          "type": "string"
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "assistant_chat",
    "name": "Talk to the assistant",
    "description": "One turn of free discussion, with no character and no scene. The thread is written to disk before the reply comes back, so nothing has to be saved by hand. Several threads can be open at once.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "thread_id": {
          "type": "string",
          "default": "",
          "title": "Discussion (empty opens a new one)",
          "maxLength": 80
        },
        "text": {
          "type": "string",
          "default": "",
          "title": "Your message",
          "maxLength": 24000,
          "x-cy-kind": "MultilineString"
        },
        "image": {
          "type": "string",
          "default": "",
          "title": "Reference image read as text first",
          "maxLength": 1000,
          "x-cy-kind": "Image"
        },
        "vision_model": {
          "type": "string",
          "default": "",
          "title": "Vision model used to read it",
          "maxLength": 60
        },
        "title": {
          "type": "string",
          "default": "",
          "title": "Rename the discussion",
          "maxLength": 200
        },
        "system": {
          "type": "string",
          "default": "",
          "title": "Standing instruction for this discussion",
          "maxLength": 8000,
          "x-cy-kind": "MultilineString"
        },
        "context_budget": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 1024,
          "maximum": 60000,
          "default": null,
          "title": "Characters of history kept"
        },
        "llm_model": {
          "type": "string",
          "default": "",
          "title": "Conversation model",
          "maxLength": 60
        },
        "device": {
          "type": "string",
          "enum": [
            "",
            "cpu",
            "cuda"
          ],
          "default": "",
          "title": "Compute device",
          "description": "Empty keeps the device recorded on the character sheet."
        },
        "temperature": {
          "type": [
            "number",
            "null"
          ],
          "minimum": 0,
          "maximum": 2,
          "default": null
        },
        "response_length": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 16,
          "maximum": 4096,
          "default": null
        },
        "seed": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": -1,
          "maximum": 2147483647,
          "default": null
        },
        "threads": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 1,
          "maximum": 64,
          "default": null
        },
        "keep_loaded": {
          "type": "boolean",
          "default": false,
          "title": "Keep the model in memory between replies"
        }
      },
      "required": [
        "text"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "text": {
          "type": "string"
        },
        "threadId": {
          "type": "string"
        },
        "title": {
          "type": "string"
        },
        "turns": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "seconds": {
          "type": "number"
        },
        "reused": {
          "type": "boolean"
        },
        "truncated": {
          "type": "boolean"
        },
        "picture": {
          "type": "object"
        },
        "context": {
          "type": "object"
        },
        "file": {
          "type": "string"
        },
        "mimeType": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "ramBytes": 1073741824,
      "cpuThreads": 8
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "list_assistant_threads",
    "name": "List discussions",
    "description": "Saved discussions, newest first.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {},
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "threads": {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "new_assistant_thread",
    "name": "Open a discussion",
    "description": "Start an empty discussion thread.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "title": {
          "type": "string",
          "default": "",
          "title": "Title",
          "maxLength": 200
        },
        "system": {
          "type": "string",
          "default": "",
          "title": "Standing instruction",
          "maxLength": 8000,
          "x-cy-kind": "MultilineString"
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "thread": {
          "type": "object"
        },
        "id": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "get_assistant_thread",
    "name": "Read a discussion",
    "description": "A discussion with all of its turns.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "thread_id": {
          "type": "string",
          "default": "",
          "title": "Discussion",
          "maxLength": 80
        }
      },
      "required": [
        "thread_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "thread": {
          "type": "object"
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "save_assistant_thread",
    "name": "Save a discussion",
    "description": "Keep the title, the standing instruction, the unsent draft and the model settings of a discussion without sending anything.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "thread_id": {
          "type": "string",
          "default": "",
          "title": "Discussion",
          "maxLength": 80
        },
        "title": {
          "type": "string",
          "default": "",
          "title": "Title",
          "maxLength": 200
        },
        "system": {
          "type": "string",
          "default": "",
          "title": "Standing instruction",
          "maxLength": 8000,
          "x-cy-kind": "MultilineString"
        },
        "draft": {
          "type": "string",
          "default": "",
          "title": "Unsent draft",
          "maxLength": 24000,
          "x-cy-kind": "MultilineString"
        },
        "llm_model": {
          "type": "string",
          "default": "",
          "title": "Model",
          "maxLength": 60
        },
        "device": {
          "type": "string",
          "enum": [
            "",
            "cpu",
            "cuda"
          ],
          "default": ""
        },
        "temperature": {
          "type": [
            "number",
            "null"
          ],
          "minimum": 0,
          "maximum": 2,
          "default": null
        },
        "response_length": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 16,
          "maximum": 4096,
          "default": null
        }
      },
      "required": [
        "thread_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "thread": {
          "type": "object"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "remove_assistant_thread",
    "name": "Remove a discussion",
    "description": "Move a discussion to data/assistant/.trash. Nothing is deleted.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "thread_id": {
          "type": "string",
          "default": "",
          "title": "Discussion",
          "maxLength": 80
        }
      },
      "required": [
        "thread_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "id": {
          "type": "string"
        },
        "trash": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "list_images",
    "name": "List the photographs",
    "description": "Every reference photograph held by the library, with the character it belongs to and whether the file is still there.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Only this character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "images": {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "add_persona_image",
    "name": "Add a photograph to a character",
    "description": "Copy a reference photograph beside the sheet. It is kept with the character, travels with an export, and can be read by a vision model to fill the appearance. The roleplay model never sees it.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "image": {
          "type": "string",
          "default": "",
          "title": "Image (PNG, JPEG, WebP, BMP)",
          "maxLength": 1000,
          "x-cy-kind": "Image"
        },
        "role": {
          "type": "string",
          "default": "reference",
          "title": "What it shows",
          "enum": [
            "portrait",
            "full_body",
            "outfit",
            "detail",
            "expression",
            "setting",
            "reference"
          ]
        },
        "caption": {
          "type": "string",
          "default": "",
          "title": "Caption",
          "maxLength": 600
        }
      },
      "required": [
        "persona_id",
        "image"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "references": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "filesystemExternal"
    ],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "remove_persona_image",
    "name": "Remove a photograph",
    "description": "Move a photograph to the character's image trash. Nothing is deleted.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "file": {
          "type": "string",
          "default": "",
          "title": "File",
          "maxLength": 1000
        }
      },
      "required": [
        "persona_id",
        "file"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "default": {},
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "references": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "trash": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "verify_persona_images",
    "name": "Verify the photographs",
    "description": "Check that every photograph of a sheet is still present and unchanged.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        }
      },
      "required": [
        "persona_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "references": {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "describe_image",
    "name": "Describe a character from a photograph",
    "description": "Read a reference photograph with a vision model and return the appearance branch: build, face, hair, eyes, skin, outfit, marks, accessories, and the visual tags that every later image prompt repeats word for word. Two passes: the model first describes the picture in free prose (returned as observation, in English), then writes the fields from that observation in the language asked, as phrases rather than single words. The result is a proposal — apply it with apply_proposal.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "persona": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "format": {
              "type": "string",
              "default": "cytools-personarp-persona"
            },
            "schemaVersion": {
              "type": "integer",
              "default": 1
            },
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "New character",
              "title": "Character name"
            },
            "aliases": {
              "type": "array",
              "default": [],
              "title": "Other names",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 120
              }
            },
            "pronouns": {
              "type": "string",
              "maxLength": 60,
              "default": "",
              "title": "Pronouns"
            },
            "age": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Age"
            },
            "species": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Species or kind"
            },
            "world_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "World",
              "description": "The shared lore this character belongs to."
            },
            "summary": {
              "type": "string",
              "maxLength": 1200,
              "default": "",
              "title": "Pitch",
              "description": "Two lines that place the character."
            },
            "tags": {
              "type": "array",
              "default": [],
              "title": "Tags",
              "maxItems": 64,
              "items": {
                "type": "string",
                "maxLength": 60
              }
            },
            "enabled": {
              "type": "boolean",
              "default": true,
              "title": "Roleplay this sheet"
            },
            "appearance": {
              "type": "object",
              "title": "Appearance",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "In one look"
                },
                "build": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Build and height"
                },
                "face": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Face"
                },
                "hair": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Hair"
                },
                "eyes": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Eyes"
                },
                "skin": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Skin"
                },
                "outfit": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Usual outfit"
                },
                "marks": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Scars, tattoos, distinguishing marks"
                },
                "accessories": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Carried items and accessories"
                },
                "age_reading": {
                  "type": "string",
                  "maxLength": 120,
                  "default": "",
                  "title": "Apparent age"
                },
                "visual_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Visual tags",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  },
                  "description": "Short tags reused verbatim in image prompts, for consistency."
                },
                "negative_tags": {
                  "type": "array",
                  "default": [],
                  "title": "Never depict",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "style_reference": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Rendering style",
                  "description": "Art direction: medium, palette, lens, grain."
                }
              },
              "description": "Everything a renderer needs to draw this character the same way twice."
            },
            "references": {
              "type": "array",
              "default": [],
              "maxItems": 32,
              "title": "Reference photographs",
              "items": {
                "type": "object",
                "title": "Reference photograph",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "File"
                  },
                  "role": {
                    "type": "string",
                    "default": "reference",
                    "title": "What it shows",
                    "enum": [
                      "portrait",
                      "full_body",
                      "outfit",
                      "detail",
                      "expression",
                      "setting",
                      "reference"
                    ]
                  },
                  "caption": {
                    "type": "string",
                    "maxLength": 600,
                    "default": "",
                    "title": "Caption"
                  },
                  "sha256": {
                    "type": "string",
                    "maxLength": 64,
                    "default": "",
                    "title": "Fingerprint"
                  },
                  "width": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "height": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "bytes": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                  },
                  "mimeType": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "",
                    "title": "Type"
                  },
                  "added": {
                    "type": "string",
                    "maxLength": 40,
                    "default": "",
                    "title": "Added"
                  }
                }
              }
            },
            "personality": {
              "type": "object",
              "title": "Personality",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "summary": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "In one sentence"
                },
                "traits": {
                  "type": "array",
                  "default": [],
                  "title": "Traits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 80
                  }
                },
                "values": {
                  "type": "array",
                  "default": [],
                  "title": "Values",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                },
                "desires": {
                  "type": "array",
                  "default": [],
                  "title": "Wants",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "fears": {
                  "type": "array",
                  "default": [],
                  "title": "Fears",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "flaws": {
                  "type": "array",
                  "default": [],
                  "title": "Flaws",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "quirks": {
                  "type": "array",
                  "default": [],
                  "title": "Quirks and habits",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "humour": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Sense of humour"
                },
                "temperament": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Baseline temperament"
                },
                "moral_compass": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Moral compass"
                }
              },
              "description": "Who the character is, independent of any scene."
            },
            "speech": {
              "type": "object",
              "title": "Speech",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "style": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Speaking style"
                },
                "register": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Register",
                  "description": "Formal, street, archaic, clinical..."
                },
                "vocabulary": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Vocabulary and imagery"
                },
                "accent": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Accent"
                },
                "verbal_tics": {
                  "type": "array",
                  "default": [],
                  "title": "Verbal tics",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 120
                  }
                },
                "catchphrases": {
                  "type": "array",
                  "default": [],
                  "title": "Catchphrases",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "title": "Languages spoken",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  }
                },
                "narration_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "Short actions between asterisks, then dialogue.",
                  "title": "Narration style"
                },
                "example_dialogues": {
                  "type": "string",
                  "maxLength": 6000,
                  "default": "",
                  "title": "Example dialogues"
                }
              },
              "description": "How the character sounds on the page."
            },
            "background": {
              "type": "object",
              "title": "Background",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "origin": {
                  "type": "string",
                  "maxLength": 1200,
                  "default": "",
                  "title": "Origin"
                },
                "story": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "",
                  "title": "Life story"
                },
                "occupation": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Occupation or role"
                },
                "skills": {
                  "type": "array",
                  "default": [],
                  "title": "Skills",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "possessions": {
                  "type": "array",
                  "default": [],
                  "title": "Notable possessions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 200
                  }
                },
                "secrets": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Secrets",
                  "description": "Known to you, not necessarily revealed in play."
                },
                "factions": {
                  "type": "array",
                  "default": [],
                  "title": "Factions and affiliations",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 160
                  }
                }
              },
              "description": "Where the character comes from."
            },
            "state": {
              "type": "object",
              "title": "Current state",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "scenario": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Scene in progress"
                },
                "location": {
                  "type": "string",
                  "maxLength": 400,
                  "default": "",
                  "title": "Location"
                },
                "time": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Time and date in fiction"
                },
                "mood": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Mood"
                },
                "energy": {
                  "type": "string",
                  "maxLength": 300,
                  "default": "",
                  "title": "Physical condition"
                },
                "outfit_now": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Currently wearing"
                },
                "goals": {
                  "type": "array",
                  "default": [],
                  "title": "Immediate goals",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "tensions": {
                  "type": "array",
                  "default": [],
                  "title": "Open tensions",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 300
                  }
                },
                "updated": {
                  "type": "string",
                  "maxLength": 40,
                  "default": "",
                  "title": "Last updated"
                }
              },
              "description": "What changes as the story advances."
            },
            "memory": {
              "type": "object",
              "title": "Memory",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "facts": {
                  "type": "array",
                  "default": [],
                  "title": "Persistent facts",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 500
                  },
                  "description": "Always injected. Kept explicit: nothing is harvested from conversations without you applying it."
                },
                "episodes": {
                  "type": "array",
                  "default": [],
                  "title": "Remembered episodes",
                  "maxItems": 500,
                  "items": {
                    "type": "object",
                    "title": "Episode",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "when": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "When"
                      },
                      "summary": {
                        "type": "string",
                        "maxLength": 1200,
                        "default": "",
                        "title": "What happened"
                      },
                      "weight": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "default": 0.5
                      },
                      "session_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Session"
                      },
                      "pinned": {
                        "type": "boolean",
                        "default": false
                      }
                    }
                  }
                }
              },
              "description": "What the character carries between sessions."
            },
            "relationships": {
              "type": "array",
              "default": [],
              "maxItems": 200,
              "title": "Relationships",
              "items": {
                "type": "object",
                "title": "Relationship",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "persona_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Other character"
                  },
                  "name": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "Name as known",
                    "description": "Kept so an exported sheet still reads when the other persona is absent."
                  },
                  "type": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Kind of bond",
                    "description": "sibling, rival, mentor, lover, employer..."
                  },
                  "label": {
                    "type": "string",
                    "maxLength": 120,
                    "default": "",
                    "title": "How this character names them"
                  },
                  "sentiment": {
                    "type": "number",
                    "minimum": -1.0,
                    "maximum": 1.0,
                    "default": 0.0,
                    "description": "-1 hostile, 0 neutral, 1 devoted."
                  },
                  "trust": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0,
                    "default": 0.5
                  },
                  "history": {
                    "type": "string",
                    "maxLength": 3000,
                    "default": "",
                    "title": "Shared history"
                  },
                  "tension": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Current tension"
                  },
                  "secret": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Kept from them"
                  },
                  "known": {
                    "type": "boolean",
                    "default": true,
                    "title": "They have met",
                    "description": "False for a one-sided or rumoured bond."
                  }
                }
              }
            },
            "voice": {
              "type": "object",
              "title": "Voice",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Speak replies"
                },
                "voice_id": {
                  "type": "string",
                  "maxLength": 80,
                  "default": "",
                  "title": "Stable voice",
                  "description": "Identifier of a stable voice in data/voices."
                },
                "backend": {
                  "type": "string",
                  "enum": [
                    "qwen3tts",
                    "piper",
                    "none"
                  ],
                  "default": "qwen3tts"
                },
                "model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "1.7B-CustomVoice",
                  "title": "Voice model"
                },
                "speaker": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Preset speaker",
                  "description": "Used when no stable voice is attached."
                },
                "language": {
                  "type": "string",
                  "default": "Auto",
                  "title": "Spoken language",
                  "enum": [
                    "Auto",
                    "French",
                    "English",
                    "Spanish",
                    "German",
                    "Italian",
                    "Portuguese",
                    "Russian",
                    "Chinese",
                    "Japanese",
                    "Korean"
                  ],
                  "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
                },
                "languages": {
                  "type": "array",
                  "default": [],
                  "maxItems": 10,
                  "title": "Other languages",
                  "items": {
                    "type": "object",
                    "title": "Voice in one language",
                    "default": {},
                    "additionalProperties": false,
                    "properties": {
                      "language": {
                        "type": "string",
                        "enum": [
                          "French",
                          "English",
                          "Spanish",
                          "German",
                          "Italian",
                          "Portuguese",
                          "Russian",
                          "Chinese",
                          "Japanese",
                          "Korean"
                        ],
                        "default": "English",
                        "title": "Language"
                      },
                      "source": {
                        "type": "string",
                        "enum": [
                          "same",
                          "voice",
                          "design",
                          "preset"
                        ],
                        "default": "same",
                        "title": "Voice used",
                        "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                      },
                      "accent": {
                        "type": "string",
                        "enum": [
                          "keep",
                          "native"
                        ],
                        "default": "keep",
                        "title": "Accent",
                        "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                      },
                      "voice_id": {
                        "type": "string",
                        "maxLength": 80,
                        "default": "",
                        "title": "Stable voice for this language"
                      },
                      "description": {
                        "type": "string",
                        "maxLength": 800,
                        "default": "",
                        "title": "Voice to invent for this language"
                      },
                      "speaker": {
                        "type": "string",
                        "maxLength": 60,
                        "default": "Ryan",
                        "title": "Preset speaker"
                      },
                      "instruction": {
                        "type": "string",
                        "maxLength": 1000,
                        "default": "",
                        "title": "Direction for this language",
                        "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                      },
                      "seed": {
                        "type": "integer",
                        "minimum": -1,
                        "maximum": 2147483647,
                        "default": -1,
                        "title": "Seed",
                        "description": "-1 keeps the seed of the main voice."
                      }
                    },
                    "description": "One entry per language the character should speak differently."
                  },
                  "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
                },
                "speed": {
                  "type": "number",
                  "minimum": 0.25,
                  "maximum": 4.0,
                  "default": 1.0
                },
                "pitch": {
                  "type": "number",
                  "minimum": -12.0,
                  "maximum": 12.0,
                  "default": 0.0
                },
                "instruction": {
                  "type": "string",
                  "maxLength": 2000,
                  "default": "",
                  "title": "Standing voice direction",
                  "description": "How this character always sounds, independent of the line."
                },
                "description": {
                  "type": "string",
                  "maxLength": 800,
                  "default": "",
                  "title": "Voice to invent",
                  "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
                },
                "use_persona_style": {
                  "type": "boolean",
                  "default": true,
                  "title": "Derive delivery from the persona and the scene"
                },
                "annotations": {
                  "type": "boolean",
                  "default": true,
                  "title": "Let the model write [tone:] and [pause:] marks"
                },
                "speak_narration": {
                  "type": "boolean",
                  "default": false,
                  "title": "Also speak *stage directions*",
                  "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
                },
                "delivery": {
                  "type": "string",
                  "enum": [
                    "paragraphs",
                    "complete"
                  ],
                  "default": "paragraphs",
                  "description": "Play paragraph by paragraph, or wait for the whole take."
                }
              },
              "description": "How this character is heard."
            },
            "media": {
              "type": "object",
              "title": "Visual direction",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "enabled": {
                  "type": "boolean",
                  "default": false,
                  "title": "Ask for a scene description with each reply"
                },
                "mode": {
                  "type": "string",
                  "enum": [
                    "director",
                    "inline"
                  ],
                  "default": "director",
                  "title": "How the description is produced",
                  "description": "director: a second, constrained pass reads the reply and emits the directive, so the JSON is always valid and never leaks into the dialogue. inline: the same model is asked for both at once — one generation instead of two, but small models often skip it."
                },
                "detail": {
                  "type": "string",
                  "enum": [
                    "minimal",
                    "standard",
                    "full"
                  ],
                  "default": "standard"
                },
                "director_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "",
                  "title": "Model used for the description",
                  "description": "Empty reuses the conversation model. A larger, more instruction-following model usually writes better shot descriptions than a small roleplay model, at the cost of loading a second set of weights."
                },
                "default_shot": {
                  "type": "string",
                  "maxLength": 200,
                  "default": "medium shot, eye level",
                  "title": "Default framing"
                },
                "motion_style": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Movement style"
                },
                "camera_notes": {
                  "type": "string",
                  "maxLength": 600,
                  "default": "",
                  "title": "Camera notes"
                },
                "duration_seconds": {
                  "type": "number",
                  "minimum": 1.0,
                  "maximum": 60.0,
                  "default": 5.0
                },
                "aspect_ratio": {
                  "type": "string",
                  "maxLength": 20,
                  "default": "16:9",
                  "title": "Aspect ratio"
                },
                "extra_targets": {
                  "type": "array",
                  "default": [],
                  "title": "Extra rendering targets",
                  "maxItems": 64,
                  "items": {
                    "type": "string",
                    "maxLength": 60
                  },
                  "description": "Named forms the model should also fill in \"renderings\", for a downstream tool that expects its own shape."
                }
              },
              "description": "Movement, image and video descriptions — this Tool describes, it does not render."
            },
            "generation": {
              "type": "object",
              "title": "Generation",
              "default": {},
              "additionalProperties": false,
              "properties": {
                "llm_model": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "nymphaea",
                  "title": "Conversation model"
                },
                "device": {
                  "type": "string",
                  "enum": [
                    "cpu",
                    "cuda"
                  ],
                  "default": "cpu"
                },
                "system_prompt": {
                  "type": "string",
                  "maxLength": 8000,
                  "default": "Play the character described in this sheet. Stay coherent with the world.",
                  "title": "System prompt"
                },
                "behaviour_rules": {
                  "type": "string",
                  "maxLength": 4000,
                  "default": "",
                  "title": "Behaviour rules"
                },
                "language": {
                  "type": "string",
                  "maxLength": 60,
                  "default": "Francais",
                  "title": "Reply language"
                },
                "temperature": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 2.0,
                  "default": 0.85
                },
                "top_p": {
                  "type": "number",
                  "minimum": 0.0,
                  "maximum": 1.0,
                  "default": 0.95
                },
                "repeat_penalty": {
                  "type": "number",
                  "minimum": 0.5,
                  "maximum": 2.0,
                  "default": 1.08
                },
                "response_length": {
                  "type": "integer",
                  "minimum": 16,
                  "maximum": 4096,
                  "default": 400
                },
                "seed": {
                  "type": "integer",
                  "minimum": -1,
                  "maximum": 2147483647,
                  "default": -1
                },
                "threads": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 64,
                  "default": 4
                },
                "stay_in_character": {
                  "type": "boolean",
                  "default": true
                },
                "allow_narration": {
                  "type": "boolean",
                  "default": true
                },
                "context_budget": {
                  "type": "integer",
                  "minimum": 1024,
                  "maximum": 131072,
                  "default": 8192,
                  "description": "Characters of assembled prompt kept for the sheet, world and history together."
                }
              },
              "description": "Model settings carried by the character, so a persona reads the same way every time."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "modified": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Modified"
            },
            "revision": {
              "type": "integer",
              "minimum": 0,
              "default": 0,
              "description": "Incremented on every save; the character evolves in place and past revisions are kept next to the sheet."
            },
            "notes": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Private notes"
            }
          }
        },
        "file": {
          "type": "string",
          "default": "",
          "title": "Photograph on the sheet (empty uses the first one)",
          "maxLength": 1000
        },
        "image": {
          "type": "string",
          "default": "",
          "title": "Any image instead, read without touching a sheet",
          "maxLength": 1000,
          "x-cy-kind": "Image"
        },
        "use_existing": {
          "type": "boolean",
          "default": true,
          "title": "Show the model what the sheet already says",
          "description": "It then corrects rather than starting from nothing."
        },
        "language": {
          "type": "string",
          "default": "",
          "title": "Language of the description",
          "maxLength": 60
        },
        "llm_model": {
          "type": "string",
          "default": "",
          "title": "Vision model",
          "maxLength": 60
        },
        "device": {
          "type": "string",
          "enum": [
            "",
            "cpu",
            "cuda"
          ],
          "default": ""
        },
        "keep_loaded": {
          "type": "boolean",
          "default": false
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "proposal": {
          "type": "object"
        },
        "text": {
          "type": "string"
        },
        "target": {
          "type": "string"
        },
        "kind": {
          "type": "string"
        },
        "model": {
          "type": "string"
        },
        "source": {
          "type": "string"
        },
        "seconds": {
          "type": "number"
        },
        "sentWidth": {
          "type": "integer"
        },
        "sentHeight": {
          "type": "integer"
        },
        "file": {
          "type": "string"
        },
        "observation": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "ramBytes": 1073741824,
      "cpuThreads": 4
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "speak",
    "name": "Speak a text",
    "description": "Render speech with a character's voice, or with an explicit voice. Delivery marks written in the text — [ton: …], [pause: 400ms], [emotion: …] — steer the take and are never pronounced.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "text": {
          "type": "string",
          "default": "",
          "title": "Text to speak",
          "maxLength": 24000,
          "x-cy-kind": "MultilineString"
        },
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character whose voice to use",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "voice_id": {
          "type": "string",
          "default": "",
          "title": "Stable voice",
          "maxLength": 80
        },
        "voice": {
          "type": "object",
          "title": "Voice settings override",
          "additionalProperties": false,
          "properties": {
            "enabled": {
              "type": "boolean",
              "title": "Speak replies"
            },
            "voice_id": {
              "type": "string",
              "maxLength": 80,
              "title": "Stable voice",
              "description": "Identifier of a stable voice in data/voices."
            },
            "backend": {
              "type": "string",
              "enum": [
                "qwen3tts",
                "piper",
                "none"
              ]
            },
            "model": {
              "type": "string",
              "maxLength": 60,
              "title": "Voice model"
            },
            "speaker": {
              "type": "string",
              "maxLength": 60,
              "title": "Preset speaker",
              "description": "Used when no stable voice is attached."
            },
            "language": {
              "type": "string",
              "title": "Spoken language",
              "enum": [
                "Auto",
                "French",
                "English",
                "Spanish",
                "German",
                "Italian",
                "Portuguese",
                "Russian",
                "Chinese",
                "Japanese",
                "Korean"
              ],
              "description": "The language the character's lines are written in. It wins over the language recorded on the stable voice."
            },
            "languages": {
              "type": "array",
              "maxItems": 10,
              "title": "Other languages",
              "items": {
                "type": "object",
                "title": "Voice in one language",
                "default": {},
                "additionalProperties": false,
                "properties": {
                  "language": {
                    "type": "string",
                    "enum": [
                      "French",
                      "English",
                      "Spanish",
                      "German",
                      "Italian",
                      "Portuguese",
                      "Russian",
                      "Chinese",
                      "Japanese",
                      "Korean"
                    ],
                    "default": "English",
                    "title": "Language"
                  },
                  "source": {
                    "type": "string",
                    "enum": [
                      "same",
                      "voice",
                      "design",
                      "preset"
                    ],
                    "default": "same",
                    "title": "Voice used",
                    "description": "same: the character's own voice speaking this language. voice: another stable voice, typically captured from a take in this language. design: a voice invented from a description. preset: one of the preset speakers."
                  },
                  "accent": {
                    "type": "string",
                    "enum": [
                      "keep",
                      "native"
                    ],
                    "default": "keep",
                    "title": "Accent",
                    "description": "With the same voice. keep: the character keeps the accent of its own take. native: only the timbre is kept and the words are pronounced the way the model pronounces this language."
                  },
                  "voice_id": {
                    "type": "string",
                    "maxLength": 80,
                    "default": "",
                    "title": "Stable voice for this language"
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 800,
                    "default": "",
                    "title": "Voice to invent for this language"
                  },
                  "speaker": {
                    "type": "string",
                    "maxLength": 60,
                    "default": "Ryan",
                    "title": "Preset speaker"
                  },
                  "instruction": {
                    "type": "string",
                    "maxLength": 1000,
                    "default": "",
                    "title": "Direction for this language",
                    "description": "Read by invented and preset voices. A cloned voice reproduces its take and takes no written direction."
                  },
                  "seed": {
                    "type": "integer",
                    "minimum": -1,
                    "maximum": 2147483647,
                    "default": -1,
                    "title": "Seed",
                    "description": "-1 keeps the seed of the main voice."
                  }
                },
                "description": "One entry per language the character should speak differently."
              },
              "description": "How the character sounds when a translated line is spoken. A language with no entry uses the same voice, accent kept."
            },
            "speed": {
              "type": "number",
              "minimum": 0.25,
              "maximum": 4.0
            },
            "pitch": {
              "type": "number",
              "minimum": -12.0,
              "maximum": 12.0
            },
            "instruction": {
              "type": "string",
              "maxLength": 2000,
              "title": "Standing voice direction",
              "description": "How this character always sounds, independent of the line."
            },
            "description": {
              "type": "string",
              "maxLength": 800,
              "title": "Voice to invent",
              "description": "A written portrait of the voice — age, grain, pace, accent. With no stable voice attached, this is what VoiceDesign builds from, which is also the easiest way to produce the first take a stable voice is then captured from."
            },
            "use_persona_style": {
              "type": "boolean",
              "title": "Derive delivery from the persona and the scene"
            },
            "annotations": {
              "type": "boolean",
              "title": "Let the model write [tone:] and [pause:] marks"
            },
            "speak_narration": {
              "type": "boolean",
              "title": "Also speak *stage directions*",
              "description": "Off by default: the voice says the dialogue, not the narration around it. The scene directive is never spoken."
            },
            "delivery": {
              "type": "string",
              "enum": [
                "paragraphs",
                "complete"
              ],
              "description": "Play paragraph by paragraph, or wait for the whole take."
            }
          },
          "description": "Only the fields given here replace the character's own."
        },
        "language": {
          "type": "string",
          "enum": [
            "",
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ],
          "default": "",
          "title": "Language spoken",
          "description": "Empty speaks in the character's own language. Another language uses the sheet's entry for it under voice.languages: the same voice with or without its accent, another stable voice, an invented voice or a preset speaker."
        },
        "model": {
          "type": "string",
          "default": "",
          "title": "Voice model variant",
          "maxLength": 60
        },
        "device": {
          "type": "string",
          "enum": [
            "cuda",
            "cpu"
          ],
          "default": "cuda"
        },
        "seed": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": -1,
          "maximum": 2147483647,
          "default": null
        },
        "delivery": {
          "type": "string",
          "enum": [
            "",
            "paragraphs",
            "segments",
            "complete"
          ],
          "default": ""
        }
      },
      "required": [
        "text"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "file": {
          "type": "string"
        },
        "mimeType": {
          "type": "string"
        },
        "durationSeconds": {
          "type": "number"
        },
        "sampleRate": {
          "type": "integer"
        },
        "segments": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "chunks": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "mode": {
          "type": "string"
        },
        "model": {
          "type": "string"
        },
        "note": {
          "type": "string"
        },
        "generationSeconds": {
          "type": "number"
        },
        "language": {
          "type": "string"
        },
        "voicePlan": {
          "type": "object",
          "title": "Voice really used",
          "properties": {
            "language": {
              "type": "string"
            },
            "native": {
              "type": "string"
            },
            "configured": {
              "type": "boolean"
            },
            "source": {
              "type": "string"
            },
            "accent": {
              "type": "string"
            },
            "voice_id": {
              "type": "string"
            },
            "speaker": {
              "type": "string"
            },
            "mode": {
              "type": "string"
            }
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "ramBytes": 8589934592,
      "vramBytes": {
        "auto": 6442450944
      }
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "capture_voice_take",
    "name": "Capture a voice take",
    "description": "Produce the reference recording a stable voice is built from: roughly 12 to 24 seconds of speech, from a written voice description, from a preset speaker, or from your own text. Returns the take and its transcript so it can be registered straight away.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "description": {
          "type": "string",
          "default": "",
          "title": "Voice to invent",
          "maxLength": 800,
          "x-cy-kind": "MultilineString"
        },
        "speaker": {
          "type": "string",
          "default": "",
          "title": "Preset speaker",
          "maxLength": 60
        },
        "text": {
          "type": "string",
          "default": "",
          "title": "What the take says",
          "maxLength": 4000,
          "x-cy-kind": "MultilineString"
        },
        "model": {
          "type": "string",
          "default": "",
          "title": "Voice model variant",
          "maxLength": 60
        },
        "language": {
          "type": "string",
          "enum": [
            "",
            "Auto",
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ],
          "default": "",
          "title": "Language of the take",
          "description": "Empty uses the character's spoken language. With no text given, the default take is written in this language."
        },
        "device": {
          "type": "string",
          "enum": [
            "cuda",
            "cpu"
          ],
          "default": "cuda"
        },
        "seed": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": -1,
          "maximum": 2147483647,
          "default": null
        },
        "transcribe": {
          "type": "boolean",
          "default": false,
          "title": "Transcribe the take instead of trusting the written text",
          "description": "Slower, but it records what the model really said."
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "file": {
          "type": "string"
        },
        "workspaceFile": {
          "type": "string"
        },
        "transcript": {
          "type": "string"
        },
        "durationSeconds": {
          "type": "number"
        },
        "inRange": {
          "type": "boolean"
        },
        "advice": {
          "type": "string"
        },
        "mode": {
          "type": "string"
        },
        "model": {
          "type": "string"
        },
        "language": {
          "type": "string"
        },
        "mimeType": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "ramBytes": 8589934592,
      "vramBytes": {
        "auto": 6442450944
      }
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "create_stable_voice",
    "name": "Create a stable voice",
    "description": "Register a recording as a reusable voice. Every later line of that character is cloned from this take, so the voice stops drifting between replies and between sessions. The exact words of the take are required; they can be transcribed here.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "name": {
          "type": "string",
          "default": "",
          "title": "Voice name",
          "maxLength": 120
        },
        "audio": {
          "type": "string",
          "default": "",
          "title": "Recording",
          "maxLength": 1000,
          "x-cy-kind": "File"
        },
        "transcript": {
          "type": "string",
          "default": "",
          "title": "Exact words of the recording",
          "maxLength": 4000,
          "x-cy-kind": "MultilineString"
        },
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Character this voice belongs to",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        },
        "attach": {
          "type": "boolean",
          "default": true,
          "title": "Attach it to that character straight away"
        },
        "for_language": {
          "type": "string",
          "enum": [
            "",
            "French",
            "English",
            "Spanish",
            "German",
            "Italian",
            "Portuguese",
            "Russian",
            "Chinese",
            "Japanese",
            "Korean"
          ],
          "default": "",
          "title": "Attach it for one language only",
          "description": "Empty makes it the character's main voice. A language makes it the voice of that language only — the main voice is kept."
        },
        "model": {
          "type": "string",
          "default": "1.7B-Base",
          "title": "Voice model variant",
          "maxLength": 60
        },
        "language": {
          "type": "string",
          "default": "Auto",
          "title": "Language",
          "maxLength": 40
        },
        "description": {
          "type": "string",
          "default": "",
          "title": "Notes on the voice",
          "maxLength": 2000
        },
        "source": {
          "type": "string",
          "enum": [
            "generated",
            "imported",
            "designed"
          ],
          "default": "generated"
        },
        "transcribe": {
          "type": "boolean",
          "default": false,
          "title": "Transcribe the recording to obtain the exact words"
        },
        "device": {
          "type": "string",
          "enum": [
            "cuda",
            "cpu"
          ],
          "default": "cuda"
        }
      },
      "required": [
        "name",
        "audio"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "voice": {
          "type": "object",
          "title": "Stable voice",
          "default": {},
          "additionalProperties": false,
          "properties": {
            "id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Identifier"
            },
            "name": {
              "type": "string",
              "maxLength": 120,
              "default": "",
              "title": "Name"
            },
            "persona_id": {
              "type": "string",
              "maxLength": 80,
              "default": "",
              "title": "Owning persona"
            },
            "backend": {
              "type": "string",
              "enum": [
                "qwen3tts",
                "piper"
              ],
              "default": "qwen3tts"
            },
            "model": {
              "type": "string",
              "maxLength": 60,
              "default": "1.7B-Base",
              "title": "Voice model",
              "description": "Cloning runs on a Base variant; CustomVoice and VoiceDesign cannot reproduce a reference recording."
            },
            "reference_audio": {
              "type": "string",
              "maxLength": 1000,
              "default": "",
              "title": "Reference recording"
            },
            "reference_text": {
              "type": "string",
              "maxLength": 4000,
              "default": "",
              "title": "Exact transcript of the reference"
            },
            "reference_seconds": {
              "type": "number",
              "minimum": 0.0,
              "maximum": 600.0,
              "default": 0.0
            },
            "reference_sha256": {
              "type": "string",
              "maxLength": 64,
              "default": "",
              "title": "Reference fingerprint"
            },
            "source": {
              "type": "string",
              "default": "generated",
              "enum": [
                "generated",
                "imported",
                "designed"
              ],
              "description": "generated: built from a take produced here. imported: built from a recording you supplied. designed: built from a written voice description."
            },
            "description": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Voice description"
            },
            "language": {
              "type": "string",
              "maxLength": 40,
              "default": "Auto",
              "title": "Language"
            },
            "seed": {
              "type": "integer",
              "minimum": -1,
              "maximum": 2147483647,
              "default": -1
            },
            "locked": {
              "type": "boolean",
              "default": false,
              "title": "Locked",
              "description": "A locked voice refuses silent parameter drift."
            },
            "created": {
              "type": "string",
              "maxLength": 40,
              "default": "",
              "title": "Created"
            },
            "notes": {
              "type": "string",
              "maxLength": 2000,
              "default": "",
              "title": "Notes"
            }
          },
          "description": "A reusable voice built from a short reference take."
        },
        "id": {
          "type": "string"
        },
        "attached": {
          "type": "boolean"
        },
        "forLanguage": {
          "type": "string"
        },
        "warning": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "filesystemExternal"
    ],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "list_voices",
    "name": "List stable voices",
    "description": "Voices in the library, with their reference take.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "persona_id": {
          "type": "string",
          "default": "",
          "title": "Only this character",
          "maxLength": 80,
          "pattern": "^$|^[a-z0-9][a-z0-9-]{0,79}$"
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "voices": {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "verify_voice",
    "name": "Verify a stable voice",
    "description": "Check that the reference recording is still present and unchanged. A changed reference means the voice would no longer sound the same.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "voice_id": {
          "type": "string",
          "default": "",
          "title": "Voice",
          "maxLength": 80
        }
      },
      "required": [
        "voice_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "id": {
          "type": "string"
        },
        "ok": {
          "type": "boolean"
        },
        "reason": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "remove_voice",
    "name": "Remove a stable voice",
    "description": "Move a voice and its recording to data/voices/.trash. Nothing is deleted.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "voice_id": {
          "type": "string",
          "default": "",
          "title": "Voice",
          "maxLength": 80
        }
      },
      "required": [
        "voice_id"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "id": {
          "type": "string"
        },
        "trash": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false
  },
  {
    "id": "transcribe",
    "name": "Transcribe a recording",
    "description": "Speech to text with Whisper, for a reference take or for dictating a message.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "audio": {
          "type": "string",
          "default": "",
          "title": "Recording",
          "maxLength": 1000,
          "x-cy-kind": "File"
        },
        "language": {
          "type": "string",
          "default": "",
          "title": "Language code (empty detects it)",
          "maxLength": 8
        },
        "device": {
          "type": "string",
          "enum": [
            "cuda",
            "cpu"
          ],
          "default": "cuda"
        },
        "timestamps": {
          "type": "boolean",
          "default": true
        }
      },
      "required": [
        "audio"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "text": {
          "type": "string"
        },
        "segments": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "durationSeconds": {
          "type": "number"
        },
        "seconds": {
          "type": "number"
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "filesystemExternal"
    ],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "ramBytes": 6442450944,
      "vramBytes": {
        "auto": 4294967296
      }
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "list_voice_models",
    "name": "List voice models",
    "description": "Speech models and their installation state, size, licence and source.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "verify": {
          "type": "boolean",
          "default": false
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "models": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "engine": {
          "type": "object"
        },
        "workers": {
          "type": "object"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true
  },
  {
    "id": "install_voice_model",
    "name": "Install a voice model",
    "description": "Download, resume or repair a speech model. The licence must be accepted personally.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "model": {
          "type": "string",
          "default": "",
          "title": "Model",
          "maxLength": 80
        },
        "accept_license": {
          "type": "boolean",
          "default": false,
          "title": "I personally accept this model licence"
        }
      },
      "required": [
        "model"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "model": {
          "type": "string"
        },
        "installed": {
          "type": "boolean"
        },
        "sizeBytes": {
          "type": "integer"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "network"
    ],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "install_voice_engine",
    "name": "Install the voice engine",
    "description": "Create or repair the private speech environment (PyTorch, Qwen3-TTS, Whisper) at its final path, then import-check it. Nothing is recorded as installed before that passes.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "cpu_only": {
          "type": "boolean",
          "default": false,
          "title": "Accept a CPU-only engine (much slower)"
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "installed": {
          "type": "boolean"
        },
        "log": {
          "type": "string"
        },
        "report": {
          "type": "object"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "network"
    ],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "resourceRequirements": {
      "diskBytes": 9663676416
    },
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "release_voice",
    "name": "Release the voice workers",
    "description": "Stop the speech processes and free their RAM and VRAM.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {},
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "released": {
          "type": "boolean"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false,
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "list_models",
    "name": "List conversation models",
    "description": "Catalogue with installation state, size, bytes present, licence and source.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "verify": {
          "type": "boolean",
          "default": false,
          "title": "Re-check the SHA-256 of installed files"
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "models": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "engine": {
          "type": "object"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true
  },
  {
    "id": "install_llm",
    "name": "Install a conversation model",
    "description": "Download, resume or repair the weights of one catalogue model. The licence must be accepted personally first.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "model": {
          "type": "string",
          "default": "",
          "title": "Model",
          "maxLength": 60
        },
        "accept_license": {
          "type": "boolean",
          "default": false,
          "title": "I personally accept this model licence"
        }
      },
      "required": [
        "model"
      ]
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "model": {
          "type": "string"
        },
        "installed": {
          "type": "boolean"
        },
        "sizeBytes": {
          "type": "integer"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "network"
    ],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "install_cuda",
    "name": "Install the NVIDIA CUDA engine",
    "description": "Download and verify the Windows x64 CUDA build of llama.cpp, then test it against the installed driver before recording it.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {},
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "installed": {
          "type": "boolean"
        },
        "version": {
          "type": "string"
        },
        "devices": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "network"
    ],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "unload_model",
    "name": "Unload the resident model",
    "description": "Stop the conversation server and release its RAM and VRAM reservation.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {},
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "loaded": {
          "type": "boolean"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": false,
    "supportsProgress": false,
    "exclusiveGroups": [
      "gpu"
    ]
  },
  {
    "id": "diagnose_backend",
    "name": "Diagnose",
    "description": "Models, engines, devices, library counts and the storage layout actually in use.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "verify": {
          "type": "boolean",
          "default": false
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "models": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "engine": {
          "type": "object"
        },
        "library": {
          "type": "object"
        },
        "platform": {
          "type": "string"
        },
        "resident": {
          "type": "object"
        },
        "paths": {
          "type": "object"
        },
        "file": {
          "type": "string"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true
  },
  {
    "id": "update",
    "name": "Update",
    "description": "Check, stage, activate or roll back the application or the engine. Weights follow their own catalogue. data/ is never part of a replacement.",
    "inputSchema": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "kind": {
          "type": "string",
          "enum": [
            "app",
            "engine"
          ],
          "default": "engine"
        },
        "action": {
          "type": "string",
          "enum": [
            "check",
            "download",
            "activate",
            "rollback"
          ],
          "default": "check"
        },
        "repository": {
          "type": "string",
          "default": "",
          "title": "GitHub repository (owner/name)",
          "maxLength": 200,
          "description": "Empty uses the repository this application ships with (release.json)."
        }
      },
      "required": []
    },
    "outputSchema": {
      "type": "object",
      "additionalProperties": true,
      "properties": {
        "message": {
          "type": "string"
        },
        "version": {
          "type": "string"
        },
        "updateAvailable": {
          "type": "boolean"
        }
      }
    },
    "supportedBackends": [],
    "permissions": [
      "network"
    ],
    "canRunAsync": true,
    "canCancel": true,
    "supportsProgress": true,
    "exclusiveGroups": [
      "gpu"
    ]
  }
]
```

## Host project instructions

# Creating and maintaining CyTools_PersonaRP

Mesh Tools must follow Docs/MeshViewer.md: use --desktop --mesh-viewer, open completed
results in the embedded viewport, provide orbit/free mouse-keyboard navigation,
close inspection, scene presets and studio/sun lighting. Static images are insufficient.

Read Docs/SharedInstallation.md. Provide configurable local/shared download storage
and explicit versioned CUDA Toolkit selection. Keep Python private, never move
existing models or accept provider terms implicitly. Expose access-required states
and official links to users and AI clients. Ship without weights and heavy caches.

Read README.md, CyTool.json and tool.py before modifying this tool.
Read Docs/Localization.md. English is the default UI language; French is selectable
and persisted. Options includes language, theme, text scale and component licenses.
Add every new visible string to app/locales/ui.json (en/fr); never translate user data.
Read Docs/GenerationConfigurations.md. Save/load configuration and optional generation
autosave are mandatory. Use explicit configure_generation callbacks; exclude secrets.
For desktop layout these files are inside app/. Read Docs/StandaloneDelivery.md too.
Every user-facing Tool must ship a usable Dear ImGui UI, a Windows .exe and a suitable
Linux launcher. Final root: launcher(s), LISEZ-MOI.md, app/, data/, runtime/ only.
Provide guided model access/download/resume in the UI and staged GitHub updates with
rollback and data preservation. Do not claim a scaffold is a finished application.
Read CyToolsGuide.md (local copy) or CyToolsCore Docs/AgentGuide.md as the implementation contract.
Run `cytools docs` to locate the complete documentation installed with the SDK.

1. Declare every operation in CyTool.json: inputSchema, outputSchema, supportedBackends,
   permissions, resourceRequirements and actual platform support.
2. Register one handler per declared operation in create_runtime().
3. Handler signature: handler(context, parameters) -> JSON-serializable outputs.
4. Check context.cancellation during loops; use context.cancellation.sleep() for waits.
5. Create outputs using context.path('outputs/name.ext'). Never share a fixed output path.
6. Use context.progress(percent, currentStep='...') when supportsProgress is true.
7. Use runtime.register(id, handler, estimate=...) for parameter-dependent RAM/VRAM.
8. Do not implement a second scheduler, job registry, authentication system or MCP parser.
9. No UI, specific AI model or external CLI is required by the core.
10. Treat external files and executable arguments as untrusted; use argv, never shell interpolation.
11. Add real operation tests (invalid inputs, failure, cancellation, output validity).
12. Run: cytools validate CyTool.json; python -m unittest -v; python tool.py describe;
    python tool.py invoke echo --params-file params.json.
13. Document dependencies, model licenses, platform verification and limitations honestly.
14. A descriptor does not implement a backend. Do not claim a capability without code and tests.

User operation parameters cannot choose clientId, owner or a different session.
Permissions belong to the authenticated transport context. Heavy/untrusted runtimes
belong in ProcessWorker; in-process cancellation is cooperative, not forcible.
# Standalone diagnostics and model extensions

Read Docs/StandaloneDiagnosticsAndModels.md. Ship a selectable/copyable application log,
explicit planned/actual video resolution, a local model library and compatible LoRA/device
controls. Save the effective selections in generation recipes. Do not claim unsupported
CPU paths, arbitrary architecture compatibility or generic four-step acceleration.


Lire [Docs/FullOperationAccess.md](Docs/FullOperationAccess.md) : inventaire des capacités natives, parité complète des options métier entre IA et standalone, contrats de sorties composables et preuves de validation. Un formulaire simplifié ne limite pas le contrat du Tool.

Lire Docs/AutomaticInputs.md (AutomaticInputs.md depuis Docs) : chemins absolus acceptés pour les entrées locales, copie automatique privée par job, aucune copie manuelle exigée de l’IA.


## Task-owned files (SDK 0.9.0)

Read Docs/TaskFiles.md (TaskFiles.md from this Docs directory). Configure input roots and all file fields for automatic imports; AI sessions are temporary by default. FinishTask removes imported copies and generated workspaces after workers stop; export wanted results first. Standalone sessions explicitly use temporary=False.

## Modular CyUI maintenance

Read Docs/CyUIMigration.md before changing the standalone UI. The selected upstream
files in cyui.py and cyui_modules/ are unchanged and pinned/hash-checked by
cyui-source.json. Do not patch them in the application or reintroduce a private
palette/widget implementation. Refresh from the recorded checkout with
scripts/sync_cyui.py. Keep host adapters outside the library and import only used
families. Domain validation, decoding/rendering, jobs, persistence, task ownership
and Undo remain in this application. Preserve documented advanced-editor gaps and
all existing interactions. Run tests/test_modular_ui.py and the relevant native
UI tests; keep the root LICENCES/CyUI-MIT.txt and Options source attribution.


## Native AI communication (Core 0.12.0)

The packaged CyMCPSDK 0.7.1 library implements CLI, JSONL, HTTP and MCP.
Call `ai_communication_status` with `includeOperations: true` for the effective complete
operation schemas, backends, permissions and resources. Use `DescribeOperation`,
`CanRun` and `EstimateResources` before `SubmitJob`; poll `GetJob` or consume `GetEvents`.
MCP provides `op_<operationId>` and the generic `cy_submit_job`; do not flatten or omit
advanced parameters. Absolute readable input paths are imported automatically.
AI sessions are temporary: export wanted results with `cy_export_job` before
`cy_finish_task`; a CLI invocation uses `--export-dir` to retain files.
Never use temporary output paths after task cleanup. Preserve explicit consent for
licences and destructive business actions; discovery does not grant permissions.
Existing application-owned model/provider adapters remain application-owned.
The native communication upgrade does not grant an agent extra filesystem rights.
For the first upgrade from Core 0.10.x use the full Windows package, which includes
the native library. Linux/macOS native builds require validation on those platforms.


## Local MCP access {#local-mcp-access}

Core **0.12.0** embeds native CyMCPSDK commit **`34d4bca`**. From the Tool root, start
the local service explicitly:

```powershell
runtime/python/Scripts/python.exe app/tool.py --data-dir data/jobs serve --port 8766
```

Free is the initial profile: connect using only `http://127.0.0.1:8766/mcp`. All exposed
operations are callable without a token or additional transport approval. Arguments,
licence acceptance and explicit destructive-action confirmations remain business rules.
The portable API is at `/v1`; the listener binds only to 127.0.0.1.

Missing choices migrate to Free; explicit profiles are preserved. Use the server option
`--access-profile free`, `--access-profile local_controlled`, `--access-profile token_only`
or `--access-profile protected_access`. Local controlled applies host-selected permissions.
Token only and Protected require a valid token; Protected retains credential permissions.
With the command above, the choice persists in `data/jobs/communication.json`. Restart
the service to change the active profile. CLI/embedded and chat-provider permissions
are unchanged. Use `ai_communication_status` with `includeOperations: true` for discovery.

Install the full Windows package for this native runtime update; app-only updates reject
the old runtime ABI. For a local source upgrade, install the bundled wheel:

```powershell
runtime/python/Scripts/python.exe -m pip install --no-deps app/packages/cytools_core-0.12.0-py3-none-win_amd64.whl
```

Export wanted task files before `cy_finish_task`. Task cleanup preserves original inputs,
installed models, conversations and persistent project documents. Windows x64 is the
validated platform for this update; Linux/macOS native builds require target validation.


# Local MCP access profiles — Core 0.12.0

The native communication library is built from CyMCPSDK commit
`34d4bcae126bc83d1a2925b5047dac36e3d09d92` (or an explicitly selected compatible
committed revision). The default local MCP profile is **Free**. Starting HTTP is
still explicit: importing Core or opening a local Runtime does not start a server.

| Profile ID | Display name | Token | Operation policy |
| --- | --- | --- | --- |
| `free` | Free | None | All registered operations and public job controls |
| `local_controlled` | Local controlled / Local contrôlé | None | Host-selected operation permissions |
| `token_only` | Token only / Jeton seul | Required | All registered operations and public job controls |
| `protected_access` | Protected / Protégé | Required | Credential permissions and host policy |

All four profiles retain argument/output validation, task ownership, resource
budgets, cancellation and the Tool's own business rules. Free uses
`LocalAccessProfile::free`, `LocalHttpServer::UnauthenticatedLoopback` and
`Policy::allow_all()` in CyMCPSDK. Its permission scope is this HTTP host; it does
not modify stored credentials or the permissions of existing CLI/embedded clients.

## Enable the real local service

```powershell
cytool-test --data-dir ./service-data serve --port 8766
```

Connect an MCP client using only `http://127.0.0.1:8766/mcp`. The portable CyTools
JSON endpoint remains `http://127.0.0.1:8766/v1`. Both run in the same native server
and share the same Tool runtime. The address includes the endpoint path.
No account, token or additional transport approval is needed in Free.

```python
from cytools_core.transports.http import HTTPClient
client = HTTPClient('http://127.0.0.1:8766/v1')
print(client.call('DescribeTool'))
```

The native CLI also accepts the URL alone:

```powershell
cytools-native --connect http://127.0.0.1:8766/v1 describe
cytools-native --connect http://127.0.0.1:8766/v1 invoke generate_file --params-file params.json --export-dir C:/Exports/task
```

A native MCP client can use `cymcp::McpClient(url)` with no credential. Existing
stdio MCP and `--connect URL mcp` bridges continue to work. `CYTOOLS_TOKEN` remains
available for token-only/protected services; an empty token omits Authorization.

## Choose or preserve a profile

The host stores `communication.json` inside the selected runtime data directory:

```json
{"schemaVersion": 1, "accessProfile": "protected_access"}
```

A missing/empty/unset `accessProfile` migrates to `free`, preserving other settings.
An explicit supported choice is preserved. Unknown profiles, invalid JSON and
unsupported settings versions fail instead of silently opening the service.
The configuration schema is `cytools_core/schemas/local-access.schema.json`.

CLI selection is explicit and persistent:

```powershell
cytool-test --data-dir ./service-data serve --port 8766 --access-profile protected_access
```

An embedding host may call `make_server(runtime, access_profile='protected_access')`.
For local controlled access, `local_permissions=[...]` supplies its allowed manifest
permissions. Profile changes require restarting the communication host; its
`server.access` metadata reports the active native settings and `server.mcp_url`
the MCP endpoint. The diagnostic operation reports `configuredLocalAccess` separately.

In Protected, provision identities with `create-client --permission NAME` and pass
the issued credential through the private environment/vault. Only Token only
expands a verified credential's operation scope, and only within that server;
the persisted credential and other hosts remain unchanged.

## Identity and task lifetime

The server always binds **127.0.0.1**, retaining Host/Origin checks and request
bounds. Free and Local controlled share one transport-issued local principal per
running HTTP host. They do not provide per-caller token identity isolation.
Protected and Token only derive the principal from the verified credential.
Business `clientId`, `principal` or `owner` fields never choose that identity.

MCP HTTP calls span multiple POSTs. Stateless calls use a stable scope for the
transport principal; legacy MCP sessions keep their transport-issued session scope. Export wanted files before `cy_finish_task`; finish explicitly
on stateless HTTP clients. Stopping the host cleans its owned MCP tasks after
requests/workers stop. A disconnected stateless HTTP client is not an immediate
cleanup signal; temporary-session expiry remains available. Stdio bridge disconnect
cleanup and the existing reservation lifetime rules are unchanged.

## Local verification

Run `.venv/Scripts/python -m pytest -q`. Coverage includes the real reference Tool's
read/write handler over tokenless HTTP and MCP HTTP, all four profiles, argument
validation, protected isolation, persisted profile migration, native URL-only CLI,
exports and task cleanup. AIChat's existing chat tests and a Free HTTP chat turn were
also exercised locally with fixture providers, without external inference.
Windows x64 is verified here; other native platforms require their own validation.

## Shared model catalogue

Call `model_hub_sync_status` for startup registration results, `model_hub_sync` to refresh and `model_hub_check` to check compatibility. When reusing a model, consume its returned local path. Use `cy_describe_operation` for effective schemas and permissions.

## MCP discovery

Code Mode and the on-demand documentation index are enabled with CyToolsCore 0.15.1. Use `cy_tools_search` with `view: "documentation"`, `cy_resources_read` for the agent guide, and `cy_tools_execute` to chain operations. Use `--mcp-catalog direct` for clients using the previous tool names.
