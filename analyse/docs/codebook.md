# Annotation codebook (version 1)

How each paragraph of a New Year's speech is labelled. The machine-readable copy is `src/kongens_tale/codebook.json`.

The unit is the paragraph. Paragraphs are numbered from 0 in the order they appear in `data/raw/speeches/text/<year>.txt` (blocks separated by a blank line). Labels are stored by year and paragraph number, so no speech text is stored with them.

## Per paragraph

| Field | Values | Rule |
|---|---|---|
| `slot` | one value | The job the paragraph does in the speech |
| `themes` | 0–2 values | The message; use `none` alone for a pure greeting |
| `topics` | 0–3 values | What is talked about |
| `tone` | one value | The dominant tone |
| `time_direction` | one value | Looking back, timeless, or looking ahead |
| `voice` | one value | Institutional, personal or mixed |
| `referents` | list, may be empty | Each real-world event, person or thing the paragraph refers to, with `what`, `when` (date or period, as precise as known), `explicitness` and `words_used` (the exact words in the text that carry the reference) |

## Per speech

`headline_themes`: one to three themes that carry the speech as a whole, most important first.

## `slot` values

| Value | Meaning |
|---|---|
| `opening` | Opening lines about New Year's Eve, the turn of the year, looking back and ahead |
| `world_situation` | The state of the world: wars, crises, international events |
| `domestic_theme` | Life in Denmark: society, events and conditions at home |
| `moral_appeal` | An appeal about how we should behave or what we should value |
| `greenland` | Greeting to or passage about Greenland |
| `faroe_islands` | Greeting to or passage about the Faroe Islands |
| `danes_abroad` | Greeting to Danes abroad, South Schleswig, seafarers |
| `services` | Thanks to armed forces, deployed personnel, police, emergency services and others on duty |
| `royal_family` | The monarch's own family, household and personal life |
| `thanks` | Thanks to the people for support, or other general thanks |
| `closing` | New Year wishes and the closing words |
| `other` | None of the above |

## `theme` values

| Value | Meaning |
|---|---|
| `togetherness` | Community and standing together |
| `care` | Looking after each other, the vulnerable, the lonely |
| `hope` | Hope, courage and optimism about the future |
| `responsibility` | Duty, personal responsibility, contributing |
| `freedom_democracy` | Freedom, democracy, rights, rule of law |
| `security` | War and peace, threats, defence, feeling safe |
| `youth` | Children, young people, the next generation |
| `gratitude` | Thankfulness and joy for what we have |
| `trust` | Trust, respect, tolerance, openness between people |
| `change` | Change, uncertainty, adapting to new times |
| `realm_unity` | The unity of Denmark, Greenland and the Faroe Islands |
| `nature_climate` | Nature, climate, the environment |
| `heritage_identity` | History, tradition, language, what it means to be Danish |
| `newcomers` | Immigrants, refugees, integration, meeting what is foreign |
| `royal_continuity` | The monarchy itself: succession, the monarch's role, jubilees |
| `none` | No theme (pure greeting or factual passage) |

## `explicitness` values

| Value | Meaning |
|---|---|
| `named` | The person, place, organisation or event is named |
| `described` | Clearly identifiable but not named (for example 'krigen i Europa') |
| `implied` | Only hinted at; a listener needs the context of the year to see it |

## `voice` values

| Value | Meaning |
|---|---|
| `institutional` | Could have been written by an official: general, formal, about society |
| `personal` | Clearly the monarch's own: 'I', family, own experiences, personal turns of phrase |
| `mixed` | Both |

## `topic` values

`ukraine_war`, `other_war_conflict`, `terrorism`, `defence_nato_conscription`, `deployed_personnel`, `police_emergency_services`, `eu_europe`, `nordic_neighbours`, `usa_great_powers`, `greenland`, `faroe_islands`, `south_schleswig_danes_abroad`, `seafarers_fishing_farming`, `refugees_migration`, `integration`, `economy_jobs`, `welfare_elderly_health`, `pandemic`, `climate_green_transition`, `nature_weather_disaster`, `children_school`, `youth_wellbeing`, `loneliness`, `technology_social_media_ai`, `volunteering_civil_society`, `sport`, `culture_arts_language`, `history_anniversary`, `church_faith_christmas`, `royal_births_weddings_children`, `royal_illness_death`, `royal_transition_jubilee`, `royal_travel_state_visits`, `royal_initiatives`, `development_aid_poverty_abroad`, `democracy_elections_politics`, `public_debate_tone`, `equality_minorities`, `disability_vulnerable_groups`, `business_innovation`, `science_research`, `new_year_ritual`, `other`

## `tone` values

`worried`, `hopeful`, `admonishing`, `grateful`, `celebratory`, `mourning`, `neutral`

## `time_direction` values

`past_year`, `timeless`, `next_year`, `mixed`

## Process

Two annotators label every speech independently, without seeing each other's labels. Agreement is measured per field with `python scripts/annotation_agreement.py`. No third opinion is used: where the annotators differ, each label counts half in the merged tables (`python scripts/merge_annotations.py`). Anything that does not fit goes under `other` with a note, and the lists are revised only between versions.

## Agreement on version 1 (53 speeches, 1,318 paragraphs)

| Field | Agreement | Kappa |
|---|---|---|
| `slot` | 0.95 | 0.94 |
| `tone` | 0.88 | 0.85 |
| `time_direction` | 0.91 | 0.87 |
| `voice` | 0.89 | 0.79 |
| `themes` | mean overlap 0.87 (identical in 80% of paragraphs) | |
| `topics` | mean overlap 0.86 (identical in 80% of paragraphs) | |
| `headline_themes` | share at least one in every speech; same first theme in 83% | |

Both annotators are the same language model given the same codebook, so these numbers show that the codebook can be applied consistently. They do not show that the labels are right.

Most common disagreements: `domestic_theme` against `moral_appeal` (30 of 69 slot differences); `hopeful` against `neutral` (47 of 154 tone differences); `mixed` against `timeless`; `mixed` against either other voice.

## Known gaps in version 1

Reported by the annotators; candidates for a version 2.

- **Slot:** no value for a greeting to Greenland and the Faroe Islands together (annotators picked `greenland`, `faroe_islands` or `other`), for greetings to the bereaved, sick or lonely, for greetings to immigrants, or for turn-of-year reflection in the middle of a speech.
- **Topic:** crime and violence; foreign policy, the UN and human rights; hybrid threats; ageing and generations; family life; bullying; traffic safety; disputes within the royal family; enjoying nature.
- **Theme:** leisure and creativity; self-acceptance.
- **Tone:** compassion; seriousness.
- **Time direction:** look-backs at history.
- Lines of verse split over several paragraphs carry little meaning one at a time.
