# Smartschool visual comparison and settings choices

14 November 2026. **Only the slightly redder Smartschool palette has been implemented. All other observations below are proposals for you to choose.** No Settings layout, wording, grouping, behavior or features were changed in this turn.

## Choose by ID

There are **162 numbered observations and choices**, including deliberate differences and unpaired states. They are not 162 confirmed bugs. IDs stay separate by area:

| IDs | Area | Items |
| --- | --- | --- |
| G01–G10 | Shared header, navigation, spacing and controls | 10 |
| T01–T04 | App-specific Tasks page | 4 |
| A01–A06 | Account/setup window | 6 |
| M01–M14 | Messages, inbox and reader | 14 |
| C01–C15 | Composer | 15 |
| P01–P24 | Planner | 24 |
| D01–D20 | Task details | 20 |
| R01–R30 | Results, period menu and reports | 30 |
| L01–L29 | LVS notes and absences | 29 |
| S01–S10 | Apple Design suggestions for Settings | 10 |

For example, choosing **S01, S02 and S05** would mean Dutch label fixes, a readable compact settings layout and clearer unavailable-AI guidance. Choosing a whole area does not automatically authorize every item marked deliberate or a new feature. Overlapping choices are cross-referenced so they can be resolved together before implementation.

## Color change already applied

All Smartschool product copper/orange accents now lean toward brick red: top bar, primary/secondary accent, light/dark selected surfaces, account circle/initial, selected navigation tint, window-control hover and account-setup accent. Liquid Glass retains its prior palette. Grade/status colors and multicolor sender identities retain their separate meanings.

| Role | Before | Now |
| --- | --- | --- |
| Smartschool bar | #A94F22 | #A94732 |
| Main light accent | #B75D28 | #B7503D |
| Main dark accent | #F3AB7F | #F2A48D |
| Secondary light accent | #A85A00 | #A34632 |
| Secondary dark accent | #E2B66D | #E3A58B |
| Pale selected surface | #FFF1E6 | #FFF0EB |
| Dark selected surface | #493021 | #49302B |

The new bar has 5.78:1 contrast with white; the main light accent has 4.97:1. The dark accent against the dark elevated surface has 7.10:1. These measured pairs meet 4.5:1; this is not a full accessibility certification. Values and hue shifts are recorded in [palette verification](palette-verification.json).

## How the comparison was made

All **35 original saved website images** are accounted for in [the reference coverage ledger](reference-coverage.md). Main matching pages were opened directly; the supplemental pages were inspected in labelled overview sheets. The ledger identifies pages with no implemented counterpart rather than pretending they match.

Fresh native app captures use synthetic records, not copied school content. The main comparison set is **1920 × 1080 logical and physical pixels at DPR 1**, rendered full screen. The reader and period menu have additional **1280 × 720 / DPR 1** captures matching their specific reference images. Composer evidence captures the actual separate window, not a compressed embedded preview. The normal Windows 125% rendering and compact 135% text captures are retained as practical context. These are actual renders, not images resized to simulate matching fonts.

Scale checking changed conclusions: the writing body is not too short, and some labels/rings/rows are smaller rather than larger at matching scale. Dates, task counts, names, signatures, lesson content and current-time position are data differences. Browser/OS chrome and JPEG softness are excluded. A screenshot cannot establish unseen website interactions, responsive behavior, animations or server correctness.

Sixteen current screenshots were captured at normal Windows scaling and sixteen at matched 1×, plus two matched smaller references, eight native account/setup captures and eighteen settings/interaction captures: **60 current native images**. The Tasks image was additionally regenerated with upcoming fixture deadlines to expose its list. The manifests record actual sizes and zero QML warnings. Setup fields remained masked and Save was not invoked. No real sync, send, schedule, account change or credentials save was performed.

Settings was independently inspected in both appearances, both color schemes, normal and compact/enlarged-text contexts. Its detailed captures predate the separate palette adjustment and are used for layout/interaction suggestions; the fresh main Settings capture shows the new tint. Real switch press/release/reversal and keyboard traversal were checked. Persistence and every possible error/AI-enabled state were not tested.

## Reading the findings

- **Visible difference:** a concrete distinction in matching saved states. It is a choice, not automatically a bug.
- **Deliberate:** your selected bar navigation, initial avatar, original accent, removed duplicates, app-only features or existing behavior. These remain unless you choose otherwise.
- **Feature/state gap:** no matching app page or website state was observed. Adding functionality or obtaining another reference is a separate decision.
- **Settings suggestion:** a proposed usability improvement using the supplied Apple Design principles. Smartschool remains flat and opaque; Apple material guidance is applied to Liquid Glass where appropriate.

The largest decisions to inspect first are page/pane spacing and density; message unread/action organization; planner toolbar and date convention; task detail panel proportions; results typography and period-menu placement; LVS charts/table hierarchy; then Settings S01/S02/S05. This reading order is not an instruction to implement them.

The executable has not been rebuilt. This report and the palette change are in the workspace; the full comparison does not claim every unseen state or every pixel has been verified.


# Shared shell, task list and account setup

These are observations and optional choices, not approved changes. The only production change in this review is the redder Smartschool accent palette. Use the IDs to select a proposal; deliberate product differences do not need to be made identical to the website.

## Shared shell

Primary evidence: original website [inbox](../smartschool-ui/website/01-messages-desktop.jpg), [navigation](../smartschool-ui/website/07-navigation-menu-desktop.jpg), [profile](../smartschool-ui/website/19-profile-desktop.jpg), and the new native [1920 × 1080 app inbox](current-1x/messages-populated.png) and [planner](current-1x/planner-populated.png). Both app images are genuinely rendered at DPR 1, not enlarged screenshots. Website JPEG softness is not a target to reproduce.

| ID | Type | Website → current app | Optional choice |
| --- | --- | --- | --- |
| G01 | Visible geometry; partly deliberate | The website header is approximately 48 pixels high in the desktop captures. The app bar is 56 logical pixels at 100%, giving it more height. The earlier request for a larger app bar explains part of this difference. | Keep the current height, or choose a slightly denser middle ground. Preserve comfortable targets and the horizontal navigation. |
| G02 | Typography | At the matched 1× size, the app's account and navigation labels are smaller and lighter in visual presence than those in the website header. Current source uses 12-pixel labels at 100%. Exact website font metrics cannot be recovered from the softened JPEG. | Modestly increase header text without increasing every page's text, then recheck the narrow layout. |
| G03 | Deliberate identity | The website shows the person's profile photo beside their name. The app shows the first-name initial in a pale circular avatar, as requested. | Keep the requested initial; using an available account photo would be a separate choice, never a copy of the reference person's photo. |
| G04 | Deliberate navigation/product scope | Website navigation includes Start, Ga naar, Vakken, Links and GO!, then Messages/Planner/Results. The app always exposes its five destinations in a different order: Tasks/Planner/Results/LVS/Messages. | Keep the five-section bar. Reorder only if wanted; adding website modules would be new feature work. The website's Ga naar menu is not a reason to restore the rejected app navigation dropdown. |
| G05 | Deliberate actions and icon treatment | The website's right-side utilities include notification count, search, help and logout. App utilities are search, settings and sync, with a contextual replacements action. Window controls are native application chrome and are excluded from the comparison. | Keep app actions reachable; optionally refine their grouping. Adding notification/help functionality needs a separate decision, not an icon-only imitation. |
| G06 | Small structural detail | The website visually divides some navigation/utility groups with thin vertical separators. The app has a continuous bar without those separators. | Add only a discreet separator between page navigation and utilities, or retain the cleaner continuous bar. |
| G07 | Recurring spacing | Website workspaces generally meet the bar and outer pane boundaries directly. The app usually adds 20 logical pixels at the sides and 12 below the bar, framing the workspace in white. | Keep breathing room, reduce the inset, or use flush edges only for multi-pane pages. Decide together with M01/P01 rather than applying two conflicting changes. |
| G08 | Deliberate removal | Planner/results website captures include a narrow colorful icon rail at the far left. That duplicate global rail was removed from the app at the user's request. Module-specific message folders and LVS navigation still have a purpose. | Preserve removal of the duplicate rail. Any remaining contextual action can be placed in its page toolbar instead. |
| G09 | Recurring icon style | Website modules use small filled, colorful illustrations. Much of the app uses a simpler outline icon set, with some text/glyph symbols mixed in. | Refine consistent stroke, size and semantic color using original artwork. Exact website artwork is unnecessary. Page-specific examples are listed in M/C/P/R/L findings. |
| G10 | Recurring control style | Website local toolbars often use lightly framed text or bare icons. App local actions more often have complete thin borders and rounded rectangular backgrounds. | Choose a common density for secondary actions. Keep clear hover/focus/press feedback; do not remove useful targets merely for resemblance. |

The new brick accent versus the website's school-specific magenta, the native window buttons, synthetic names/content and JPEG sharpness are intentional or environmental differences, not additional defects. Static references cannot establish website hover, focus, animation, reduced-motion or compact-width behavior.

## App-specific task page

Evidence: fresh [populated task page](current-1x/todo-populated.png), compared only to the upcoming-work subsection of [website student card](../smartschool-ui/website/28-student-card-desktop.jpg). There is no matching full Tasks-page screenshot among the 35 references, so these are product/usability choices rather than an exact page-fidelity score. Seven fixture deadlines were moved into the coming week solely to expose this UI; no user task was changed.

| ID | Type | Observed difference or issue | Optional choice |
| --- | --- | --- | --- |
| T01 | Deliberate page organization | App Tasks is a whole workspace with subject/type filters. The website student card shows upcoming assignments as a compact subsection beside other school information. | Keep the useful dedicated page; if wanted, make its rows borrow the denser website treatment without replacing the workflow. |
| T02 | App extension | The week graph and Gemini summary occupy a prominent full-width area before the task list. No equivalent appears in the saved website states. | Keep it prominent, make it shorter, or allow a clearly labelled collapse. Keep every existing feature reachable. |
| T03 | Observed localization gap | The fresh Dutch task capture shows Vandaag followed by English Tomorrow and This week headings. Its dates, workload summary and surrounding controls are Dutch. | Translate those actual group headings to Morgen and Deze week while preserving the internal group identities. This is documented only, not fixed in this turn. |
| T04 | Deliberate app controls | Tasks have large completion boxes, pin/focus actions, type labels, local note/body previews, and Missed/Done collection controls. The student-card subsection does not show these controls. | Retain them; optionally reduce repeated button framing or secondary metadata prominence rather than deleting functionality to match a different page. |

## Account/setup window

Evidence: fresh native [light setup](setup/performance-light.png), [dark setup](setup/performance-dark.png), and the original [website login](../smartschool-ui/website/login-desktop-2560x1440.png). Setup was opened with dummy credentials in a temporary workspace; Save was never pressed. At 135% it fits on screen and the three sensitive fields remain masked. This is account-connection setup, not the website's authentication page, so the differences below have different purposes.

| ID | Type | Website → current app | Optional choice |
| --- | --- | --- | --- |
| A01 | Deliberate native layout | Website login is a full-window promotional panel plus narrow white form, school identity and branding. App setup is a compact native form without promotional material. | Keep native compact setup. Do not import the promotion, school logo or website marketing assets. |
| A02 | Observed language inconsistency | The website reference is Dutch. App setup remains English, including heading, all labels, hints and Cancel/Save, even when the surrounding app uses Dutch. | Localize the existing setup flow. Calm Dutch examples: Verbind je Smartschool-account, Gebruikersnaam, Wachtwoord, Schooladres, Annuleren and Aanmeldgegevens bewaren. |
| A03 | Different field geometry | Website places labels and fields in one narrow vertical column. App uses a label column, entry column and small hint beneath each entry, with square native entry borders. | Keep familiar native controls or use a less dense one-column form. Any redesign should preserve validation and masked secrets. |
| A04 | Different password affordance | Website has a password-visibility eye beside its password field. The current setup shows masked fields without a reveal affordance. | Consider an explicit reveal control for each appropriate secret, with a clear accessible name; never reveal automatically. This would be a separately chosen behavior change. |
| A05 | Additional necessary setup fields | App asks for school address, optional security answer and optional Gemini key; the website screenshot's address is already implied by its URL and its form has only username/password. | Keep required connection fields. Optional advanced/AI fields could sit behind a clear disclosure with a short explanation, rather than being removed. |
| A06 | Different action purpose | Website Aanmelden initiates authentication. App Save stores connection details for the app and Cancel exits setup. | Prefer precise copy such as Aanmeldgegevens bewaren. Do not relabel it Aanmelden unless it actually authenticates at that point. |

Website password recovery, external identity providers, active authentication errors and recovery dialogs have no matching observed app state here. Their absence in this setup screenshot is not proof of a backend defect, and adding them would exceed a cosmetic choice.


# Planner, task details, results, reports and LVS — website comparison

Read-only audit, 14 November 2026. No production source was changed. These are choices for the user, not an implementation plan or a numerical fidelity score.

## Evidence and comparison limits

The current side is the **fresh, pointer-clean, post-palette** native set. Primary fullscreen app evidence is `research/visual-audit/current-1x/`, with1920×1080 physical/logical pixels and DPR1.0, matching original website02–10. AF is separately captured at1280×720/DPR1.0 to match W32. Manifests in those folders confirm the dimensions. `research/visual-audit/current/` remains useful practical1860×1080/DPR1.25 evidence but is not the primary calibration below. All primary current images were directly reinspected after the calibration captures. The synthetic fixture has25tasks/27lessons/12results/6notes/12absences. Original website02–10 remain relatively soft JPEGs;32/33 are crisp1280×720. Exact CSS font metrics are not inferred from blur; geometry is compared in matched viewports, with AT additionally compared compositionally to W33.

Evidence keys used in every finding:

|Key|Image path|
|---|---|
|W02|`research/smartschool-ui/website/02-planner-desktop.jpg`|
|W03|`research/smartschool-ui/website/03-planner-lessons-desktop.jpg`|
|W04|`research/smartschool-ui/website/04-task-detail-desktop.jpg`|
|W05|`research/smartschool-ui/website/05-results-desktop.jpg`|
|W06|`research/smartschool-ui/website/06-reports-desktop.jpg`|
|W08|`research/smartschool-ui/website/08-lvs-desktop.jpg`|
|W09|`research/smartschool-ui/website/09-lvs-absences-desktop.jpg`|
|W10|`research/smartschool-ui/website/10-lvs-notes-desktop.jpg`|
|W32|`research/smartschool-ui/website/32-results-period-menu-desktop.jpg`|
|W33|`research/smartschool-ui/website/33-reports-popup-attempt-desktop.jpg`|
|AP|`research/visual-audit/current-1x/planner-populated.png`|
|AD|`research/visual-audit/current-1x/task-details.png`|
|AR|`research/visual-audit/current-1x/results-populated.png`|
|AF|`research/visual-audit/current-1280/results-period-filter.png`|
|AT|`research/visual-audit/current-1x/reports.png`|
|LN|`research/visual-audit/current-1x/lvs-populated.png`|
|LA|`research/visual-audit/current-1x/lvs-absences.png`|

High/medium/low below means visual salience, **not** verified bug severity. “Deliberate” preserves an explicit product preference or an app-only feature. A missing website capability is not automatically an instruction to add it. Different dates, teachers, course names, numbers and paragraph contents are fixture differences and are excluded.

## Planner

|ID|Salience/type|Website observation → fresh app difference|Evidence|Impact and optional user choice|
|---|---|---|---|---|
|P01|High / visual|The website title/date/search controls occupy one very shallow, sparsely framed toolbar. The app has taller bordered buttons and more white space above the day headers.|W02/W03 → AP|The controls read as separate boxes rather than a light toolbar, although the day-header top is now close in the matched1x captures. Choose larger targets or more restrained framing.|
|P02|Medium / deliberate|Website planner identity is a small pupil photo; app identity is a cyan initials disk marked SP.|W02/W03 → AP|Different identity cue. Keep original initials artwork, or use an authorised account image; do not copy the reference pupil photo.|
|P03|Low / visual|Website order is Today, previous/next arrows, then the range. App places previous, Today, next, then range.|W02/W03 → AP|Small muscle-memory difference. Choose one navigation order.|
|P04|Medium / visual|Website range is light text with a discreet dropdown indicator. App range is a broad outlined rounded button with bold centered text.|W02/W03 → AP|Range selection commands more attention. Choose restrained text control or current large target.|
|P05|Medium / calendar convention|Website shows a Thursday–Wednesday range beginning on the reference current date; app shows a Monday–Sunday week.|W02/W03 → AP|This is a week-convention difference, not an error caused by different sample dates. Choose rolling seven days or calendar weeks.|
|P06|Medium / visual|Website search is at the far right next to visibility and day-count controls. App search immediately follows the date button, leaving unused space after the local controls.|W02/W03 → AP|Different toolbar grouping and alignment. Choose right-aligned search/filter group or current continuous row.|
|P07|Low / visual capability|Website search displays a keyboard-shortcut hint. App search has only placeholder text.|W02/W03 → AP|Shortcut discoverability differs. Add a hint only for a shortcut the app actually supports.|
|P08|Low / deliberate wording|Website visibility control names lessons; app uses the calmer “Alles tonen”. Day-count labels have similar meaning but control treatment is larger.|W02/W03 → AP|Keep relaxed app wording, or align the nouns while preserving the larger targets.|
|P09|Medium / deliberate app feature|The app has a visible Lessenlijst button; no corresponding button appears in the website toolbar capture.|W02/W03 → AP|Extra toolbar weight, but preserves lessons without usable times. Keep it, or place it in a view menu rather than remove access.|
|P10|Medium / deliberate navigation|Website has a left module/action strip beside the calendar; app has no global left strip.|W02/W03 → AP|This was explicitly requested. Keep the removal; it should not be counted as an unfixed defect.|
|P11|High / visual|Website day labels read as mostly borderless headings, with a rounded blue current-day backing and light gray weekend shading. App day headers are full rectangular bordered cells; today fills its whole cell blue, and weekends remain white.|W02/W03 → AP|A major difference in the calendar’s top edge. Choose softer floating day labels/weekend shading or the current table-header treatment.|
|P12|Medium / visual|Website day-label emphasis is lighter and weekend labels are visibly differentiated. App labels are consistently bold dark text.|W02/W03 → AP|The app reads more like a spreadsheet. Choose lighter weekday type and a separate weekend tone, or retain uniform emphasis.|
|P13|High / visual|Website grid lines are extremely faint; the app visibly outlines the calendar and draws regular vertical and half-hour horizontal lines throughout.|W02/W03 → AP|Grid competes more strongly with lesson blocks. Choose lower-contrast grid/boundary lines or current explicit structure.|
|P14|Medium / visual|Website lesson headings combine course and room on the first line. App headings show only course; time/room/teacher/group share the smaller wrapped metadata block.|W03 → AP|Room scanning moves to a secondary line. Choose course-plus-room headings or the current hierarchy.|
|P15|Medium / visual|Website teacher/group metadata is compact and often uppercase. App metadata uses sentence case and longer wrapped runs, beginning with the time range.|W03 → AP|The same cell space has a different reading rhythm. Choose short semantic lines or the present inline metadata.|
|P16|Medium / visual|Website aqua lesson blocks have more visibly softened corners. App blocks are close to square with small rounding.|W03 → AP|Different material character. Choose website-like soft rectangles or the current flatter edges.|
|P17|High / visual|Website assignment badges can read as separate aqua strips alongside a lesson’s right edge, sometimes extending down the lesson. App flags are small top-right aqua code pills, leaving a white vertical gap below them.|W03/W04 → AP|Flags are present, but their silhouette differs. Choose full-height side flags or compact top badges; preserve the task action in either design.|
|P18|Medium / visual|App badge text is bold dark teal and the badge is distinctly rounded; website reference codes are dark on flatter aqua tabs.|W03/W04 → AP|Badge typography/material differs independently of the actual assignment type. Choose closer tab styling or current clearer pill emphasis.|
|P19|High / crowded-state issue|The app’s partially overlapping Tuesday lessons become very narrow strips; course text becomes ellipses and time metadata breaks into short fragments. Website has narrow parallel lesson blocks too, but its visible narrow blocks prioritise short course/type labels rather than long metadata runs.|W03 → AP|Current dense overlaps are difficult to read. Choose a compact overlap-specific rendering, or keep ellipsis with details/tooltip access. Different overlap counts are not themselves a defect.|
|P20|Medium / visual capability|Website sidebar heading has an add icon and a yellow date-range dropdown. App has a plain bold Eigen to-do’s heading without those adjacent controls.|W02/W03 → AP|Sidebar navigation/action hierarchy differs. Only add these controls if corresponding app behavior is wanted; otherwise choose a simpler visual heading deliberately.|
|P21|Medium / visual capability|Website shows a subdued delayed/overdue assignment line before its dated groups. The current sidebar begins directly with dated task groups.|W02/W03 → AP|No equivalent sidebar status row is visible. Choose a contextual overdue entry or keep overdue work in the app’s separate Missed collection.|
|P22|Low / calibration limit|App sidebar date headings are strongly bold and compact. The softer website JPEG does not establish an exact font-weight or gap difference independently of its different task groups.|W02/W03 → AP|Calibration limit: do not call font weight or group gaps a defect from the soft JPEG alone; obtain a sharp matched sidebar if this detail matters.|
|P23|Medium / visual|App sidebar task titles and metadata use fine compact text, with metadata combined into one often-ellipsised line. Website makes the task title a more separate reading unit above its metadata.|W02/W03 → AP|Less inline room for teacher/room/course. Choose shorter semantic metadata or current truncation; titles/counts differ because fixtures differ.|
|P24|Low / deliberate app feature|App sidebar adds a completion checkbox at the far right of each task. The website’s visible entries do not show the same checkbox column.|W02/W03 → AP|Useful local action consumes width. Keep it, reveal it contextually, or use an existing task-detail completion action.|

**Planner state limits:** W02 begins in an overnight viewport, W03 is scrolled later, and AP is positioned around08:00. This is scroll state, not evidence that the app’s time range is wrong. The1x app image shows a red current-time line near17:00 with a leading dot, consistent in concept with W02; different clock times are not a mismatch. The cleaned AP has no lesson hover tooltip; an earlier transient capture did, and it was excluded. Date-menu contents, flag overflow and narrow/mobile behavior are not shown in these original website images.

## Task detail and adjacent day schedule

|ID|Salience/type|Website observation → fresh app difference|Evidence|Impact and optional user choice|
|---|---|---|---|---|
|D01|High / visual|Website uses two separately rounded, softly shadowed windows. App day panel is rounded, but the main task panel is square-edged and almost flush with its bands.|W04 → AD|The pair does not read as the same family of floating windows. Choose consistent radius/shadow treatment or retain flat task framing.|
|D02|Medium / visual|Website day window is inset from the left and separated from the task window by a larger gutter. In the matched1x app capture, the day window is narrower and sits farther in from the left; the task window begins farther right, with a smaller inter-window gutter.|W04 → AD|The app pair is shifted right and its day context is narrower. Choose reference-like pair proportions or the current centred/main-task-first arrangement.|
|D03|High / visual capability|Website day header includes pupil photo, previous/next day controls and a date line. App day header is a text title and centered date with no visible date arrows.|W04 → AD|Day-context navigation is visually absent. Decide whether it should be navigable, rather than adding decorative arrows.|
|D04|High / visual|Website day context is a proportional time grid with clear gaps between lessons and a separate time rail. App day context is a regular stacked list with small time labels at each card’s left.|W04 → AD|It reads as a lesson list rather than a miniature day calendar. Choose proportional timing or current compact context list.|
|D05|Medium / visual|Website day blocks have a compact course/room header and small aqua side codes. App day blocks have separate course, time/room/teacher/group and optional assignment lines, with no matching side-code silhouette in this panel.|W04 → AD|The calendar and task context use different event presentations. Choose to align them or keep the context’s fuller text.|
|D06|Low / visual capability|Website day window has its own small close control. No separate close control is visible on the app day panel.|W04 → AD|The contextual panel appears tied to task dismissal. Choose independent dismissibility only if desired.|
|D07|High / visual|Website task title begins with a prominent original flag/type tile, followed by a light title. App title starts as bold text without that leading tile.|W04 → AD|The type cue and hierarchy differ. Choose an original type tile and lighter title, or retain text-first emphasis.|
|D08|Medium / visual|Website task-window top edge has several small utility chevrons/controls. App offers one large rounded close button.|W04 → AD|Utility density differs. Do not imitate unavailable actions; choose only wanted supported window controls.|
|D09|Medium / visual|Website task title aqua is more saturated, followed by a thin pale-aqua action strip. App uses a paler main band and a secondary strip with stronger text prominence.|W04 → AD|Band hierarchy differs even though both are aqua. Choose closer tone/weight relationships or the present calmer bands.|
|D10|Medium / visual|Website secondary band is a short contextual own-entry label. App repeats the full task title after Eigen to-do.|W04 → AD|A long title is displayed twice. Choose a compact context label or retain the repeated identity.|
|D11|Medium / deliberate app feature|App includes a large bordered personal-note editor and local-only character counter; no corresponding area is present in the website’s shown empty task.|W04 → AD|This app feature dominates part of the main column. Keep it expanded, collapse it initially, or place it in a secondary region; do not remove the feature merely to match an empty reference.|
|D12|Medium / deliberate app feature|App files are broad rounded buttons with a separate Offline button and an Open in Smartschool row. The website’s captured task has no files, so their equivalent website treatment is unobserved.|W04 → AD|Current file actions are visually prominent. Choose a compact original file-row style, but this is not proof that populated website file rows differ in that exact way.|
|D13|High / visual|Website right metadata appears in a softly raised white card, with a second aqua completion/type card. App uses two flat outlined white group boxes.|W04 → AD|The right column loses the reference’s contextual material hierarchy. Choose elevated metadata plus aqua completion, or retain flat frames.|
|D14|High / visual|Website metadata is compact, mostly icon plus value on one line. App uses a small label above each value, increasing the card’s vertical spacing.|W04 → AD|A smaller amount of metadata occupies more height. Choose inline facts or the current explicit labels.|
|D15|Medium / visual|Website metadata mixes recognisable coloured subject/location/person/type icons. App uses monochrome outlines, including repeated house-like glyphs for unrelated facts.|W04 → AD|Semantic icon mapping differs. Choose distinct original icons appropriate to the fact rather than copying school artwork.|
|D16|Medium / visual/data limit|Website visible facts include detailed date/time, teacher, class/group, subject and room. The current card shows course, type, published date and deadline only.|W04 → AD|The card’s information silhouette is different. Additional facts must come from genuine available task data; the synthetic record is not evidence that production data is lost.|
|D17|Medium / deliberate app feature|Website completion block shows a type-code tile and an add-to-planner action. App has an Afwerken heading, local completion checkbox and Focus button.|W04 → AD|Different workflow emphasis. Keep local completion/focus; decide whether a separate planner action is wanted and supported.|
|D18|Medium / visual|Website footer has a small Actions dropdown and blue Close button. App has a single broad brick-accent Bewaren en sluiten button.|W04 → AD|Different action hierarchy and semantics. Choose compact split actions/close only if local-note saving remains reliable.|
|D19|Low / visual/data limit|Website published-at footer shows a longer date/time string. App footer displays a compact weekday/date without time.|W04 → AD|Publication timestamp treatment differs. Use fuller formatting only where a real timestamp exists.|
|D20|Medium / locale|The fresh Dutch task panel still visibly labels its instruction card “Instructions”.|W04 → AD|A remaining app-owned mixed-language label. Choose a calm Dutch label such as “Uitleg”; content language itself should remain untouched.|

**Task state limits:** W04 is an empty-content task with a plant illustration; AD is a populated task with instructions/files. The absence of the website plant in AD is **not** a demonstrated missing empty-state illustration. A current empty-task capture and a website populated/file state would be needed to judge those exact counterparts. No claim is made about real task editing, reminder controls, window dragging or Action-menu contents from these static images.

## Results, filters and reports

|ID|Salience/type|Website observation → fresh app difference|Evidence|Impact and optional user choice|
|---|---|---|---|---|
|R01|High / visual capability|Website Results/Reports area has a slim rail with several colourful destinations and a bottom collapse chevron. App rail has two larger brick-outline icons only.|W05/W06/W32/W33 → AR/AT|Different local navigation silhouette. Keep the two actual destinations; only add other destinations if their features are wanted. This is separate from the deliberately removed global sidebar.|
|R02|Medium / visual|Website rail selection is a subtle pale backing around a colourful icon. App uses a tall outlined coloured icon and rectangular tinted selection.|W32/W33 → AR/AT|Selected navigation styling differs. Choose softer original icon/selection treatment or retain current controls.|
|R03|High / visual|Website Results title and school-year selection occupy the top of the **left list region**; the detail identity begins near the same top edge on the right. App has a page-wide title/year row, then starts its right identity below that row.|W05/W32 → AR|The right pane is pushed lower and the two halves no longer have independent headers. Choose a two-pane header or the page-wide toolbar.|
|R04|Medium / visual|Website year selector reads as large light text with a small arrow (“Huidig schooljaar”). App uses a compact outlined rounded combo (“Alle schooljaren”).|W05/W32 → AR|Visual weight differs; selected-year default is a separate product choice. Choose text-style current-year control or current explicit combo.|
|R05|Low / deliberate app feature|App adds a top-right Gemiddelden button; no matching button appears in the original website screenshots.|W05/W32 → AR|Extra toolbar emphasis. Keep averages reachable, or move them to a secondary menu.|
|R06|Medium / visual|Website course/period controls are small adjacent controls tucked under the left header. App controls are larger rounded buttons with more separation and stronger bold labels.|W32 → AR/AF|Different filter density. Choose compact filters or retain the larger targets.|
|R07|Medium / visual|Website list and reader are divided by a soft shaded vertical edge. App uses a single crisp separator line.|W05/W32 → AR|Pane depth differs. Choose a restrained shadow edge or the flat divider.|
|R08|Medium / visual|Website month headings are thin pale warm text. App month headings use a stronger brick accent, with a tighter gap above the next month after the final card in the preceding group.|W05/W32 → AR|Month breaks attract more attention. Choose lighter month type and larger month separation, or retain the stronger, denser grouping.|
|R09|Medium / visual|Website selected result has a subtle shadow and thin status-coloured outline. App selected result has a strong outline with no comparable lifted shadow.|W32 → AR|Selection reads as a hard frame rather than a raised row. Choose the softer elevation or current accessible border emphasis.|
|R10|Medium / deliberate palette|App yellow/green/blue/red bands are clearer and more saturated in places than the website’s pale pastel rows; its yellow ring is dark ochre rather than the reference’s bright yellow.|W05/W32 → AR|Threshold colours were explicitly requested. Keep the thresholds; optionally tune fill/ring shades without undoing the status mapping. Different selected scores are not a mismatch.|
|R11|Medium / visual|Website subject and period are tiny outlined rectangular tags near the row’s lower right. App renders them as plain small inline text separated by a dot.|W32 → AR|Tags are less distinct scanning targets. Choose small outlined tags or current lighter metadata.|
|R12|Low / visual|Website score strings are compact, such as13/20. App includes spaces around the slash, such as19 /20, and some decimal scores are longer.|W32 → AR|Numeric typography differs; actual values and decimals are fixture data. Choose compact score formatting if desired.|
|R13|Medium / visual capability|Some website rows show small coloured feedback/comment indicators on the right. No equivalent row-level feedback marker is visible in the current populated list.|W05/W32 → AR|Feedback availability is less discoverable from the list. Add a marker only where the app actually has feedback.|
|R14|High / visual|Website detail title begins with a subject symbol/flag tile and result name. App uses a single text line of course, middle dot and result title without a leading symbol.|W05/W32 → AR|The selected-result identity is materially different. Choose original semantic subject artwork plus title, or retain text-only identification.|
|R15|Medium / visual|Website large ring has a bright circular surface with a soft shadow and pale status-coloured interior. App ring is smaller in the matched1x result view and flat, with a thin neutral outer boundary and subtle interior tint.|W05 → AR|The score focal point has less depth. Choose raised score treatment or the current flat ring. Ring sizing is now compared at1x; choose the stronger reference focal point or the smaller app ring.|
|R16|Medium / visual|Website metadata chips use different semantic colours and imagery: calendar, subject flag, period calendar, teacher initials and a class icon. App chips share brick outline glyphs and a uniform gray pill background.|W32 → AR|Less semantic visual variety. Choose original differentiated icons/initials or the current uniform set.|
|R17|Low / data/capability limit|Website example includes a class/group chip. The current selected result has date, course, period and teacher chips but no class chip.|W32 → AR|The row of metadata has a different silhouette. Only show a class chip when genuine class information exists; this fixture does not prove data loss.|
|R18|Medium / deliberate app feature|App shows a separate feedback paragraph and Details openen button under the chips; the website selected example leaves that area empty.|W05/W32 → AR|Different content/action density. Preserve feedback/details access; the original selected record may simply lack feedback.|
|R19|High / popover geometry|Website period menu starts directly under the period trigger, with its left edge aligned to that control. In AF the menu is shifted right of the trigger and into the reader, covering the score/title area.|W32 → AF|The spatial connection to the trigger is weaker. Choose correct anchored alignment; this is visible geometry, not a claim about the source code.|
|R20|Medium / visual|Website period menu has rounded corners and a visible soft shadow. App menu is a square flat outlined rectangle.|W32 → AF|Floating-layer hierarchy differs. Choose a softly raised popover or keep flat framing.|
|R21|Medium / visual|Website menu uses small checkboxes, compact rows, colourful calendar icons and a blue select-all label. App has large checkboxes, taller rows, tiny monochrome period glyphs and a normal dark select-all label.|W32 → AF|The menu’s scanning rhythm differs even after normalising viewport proportions. Choose denser rows and clearer semantic icons, or the current large controls.|
|R22|Medium / deliberate capability|App period selection includes a selected all-periods check in the captured state; website’s all-select checkbox is empty in its captured state.|W32 → AF|This is selected filter state, not a visual defect or proof of different behavior. Retain honest selection state.|
|R23|Medium / deliberate app controls|Website Reports header is a title above a year group. App adds inline year/period combos and a prominent Refresh button next to the title.|W06/W33 → AT|The page has more toolbar chrome. Keep useful filters/refresh, or put less-used controls in a secondary menu.|
|R24|Medium / visual|Website report group label includes the word Schooljaar and uses light warm typography. App shows only the year range in a stronger brick accent.|W33 → AT|Grouping is terser and more strongly coloured. Choose fuller, lighter group labels or retain the concise year.|
|R25|Medium / visual|Website report row uses a small document/ribbon icon; app uses a much more prominent brick outline document icon.|W33 → AT|Icon emphasis differs. Choose a smaller original report icon or retain the current touch target.|
|R26|High / visual|Website row lays out title/subtitle, class and full Dutch weekday/date in relatively close columns. App spreads class and ISO date farther right, with view/download buttons occupying the row end.|W33 → AT|The document row’s alignment and reading path differ. Choose website-like column proportions and a natural date format while keeping actions accessible.|
|R27|Medium / deliberate app actions|Website visible row is primarily a linked document title; app additionally exposes Bekijken and Downloaden buttons.|W33 → AT|Adds clear operations but more button framing. Keep both, reveal them contextually, or consolidate under a supported action menu.|
|R28|Low / data limit|Website example has a small provisional-report subtitle. Current synthetic report has no status subtitle.|W33 → AT|Not proof that report status is ignored. Display that line only when source data includes a genuine status.|
|R29|Medium / visual|Website row score rings are more prominent relative to row title/metadata. The matched1280 app uses smaller rings and fine percentage type.|W32 → AF|Different result-row focal point. Choose a larger score badge or current compact rows.|
|R30|High / visual|At the matched1280 viewport, the app result cards are shorter and their title/date/tag typography is finer; more compact rows fit within the same screen space. Website card titles and dates have more vertical separation.|W32 → AF|The list is denser than the source, rather than simply using a different record count. Choose the reference’s roomier result cards or current denser scan view.|

**Report state limit:** W33 is a report-opening attempt that still shows the report list, not an opened report. It supports no assertion about an original report viewer, print controls, document chrome or popup contents. The actual website course menu, year chooser, averages view and feedback detail states are not captured in the assigned references.

## LVS notes, profile and absence records

|ID|Salience/type|Website observation → fresh app difference|Evidence|Impact and optional user choice|
|---|---|---|---|---|
|L01|High / visual|Website LVS sits in two large white, rounded, raised legacy frames on a gray canvas. App uses a gray flat sidebar and a white workspace with a thin rounded content outline.|W08/W09/W10 → LN/LA|The module’s overall legacy-window character differs. Choose a framed legacy treatment or retain the flatter app workspace.|
|L02|High / visual capability|Website left tree has school/class/pupil levels plus several categories. App has a short Leerlingenbegeleiding → Schooldossier → Notes/Absences hierarchy.|W08/W09/W10 → LN/LA|Wayfinding depth is different. Keep actual available categories; add class/pupil navigation only with genuine supported data.|
|L03|Medium / visual|Website tree rows are tightly packed and use multiple small colourful folder/record symbols. App uses much larger spaced rows with monochrome character glyphs.|W08/W09/W10 → LN/LA|The sidebar reads as modern navigation rather than a compact file tree. Choose tighter tree rows and original semantic icons or current easier targets.|
|L04|Medium / visual|Website tree uses visible hierarchy connectors/expand markers and densely indented folder levels. App has sparse indentation without the same connector structure.|W08/W09/W10 → LN/LA|Hierarchy is less visually explicit. Choose connector lines/consistent indentation or current minimal nesting.|
|L05|Medium / deliberate identity limit|Website bottom-left panel shows pupil photo/name/class. App sidebar has no pupil identity footer and ends with Alles als gelezen markeren.|W08/W09/W10 → LN/LA|Different account context and footer weight. Keep privacy-preserving identity-free navigation, or use authorised account data; do not copy the pupil photo.|
|L06|Low / deliberate app feature|App has a large bottom Mark all read action not shown in the website left tree.|W08/W09/W10 → LN/LA|Extra permanent sidebar control. Keep it, or place it in a supported notes menu.|
|L07|High / visual|Website content-frame title appears on a small attached tab across its top border. App shows a large page heading above the frame, plus a second centered module label inside it.|W09/W10 → LN/LA|The title is repeated and pushes content down. Choose attached legacy title tabs, one modern title, or current double labeling.|
|L08|Medium / visual capability|Website narrow strip between tree and content has small context/navigation icons. App transitions directly from sidebar to content without that middle strip.|W08/W09/W10 → LN/LA|Different local tools/navigation silhouette. Add only wanted supported context actions, not decorative controls.|
|L09|High / unpaired state|Website W08 opens to a pupil profile with image and basic facts. Current LN starts on note records; no matching current profile state was captured.|W08 → LN|This is an unmatched view, not evidence of a broken note screen. Decide whether a pupil profile is wanted; do not invent account facts.|
|L10|Medium / visual|Website notes start close to the legacy frame’s top/year heading. App adds page title, centered module label and substantial white space before the first year/record.|W10 → LN|Less vertical room for records. Choose more compact heading structure or current spacious framing.|
|L11|Medium / visual|Website year headings use a restrained line with a small label. App uses a bold year and a relatively heavy horizontal divider.|W09/W10 → LN/LA|Group boundaries are more prominent. Choose finer year separators or current emphasis.|
|L12|High / visual|Website note headers have a gray gradient/beveled bar and small collapse marker. App headers are flat pale gray bands with strong bold titles.|W10 → LN|A major difference in the legacy record appearance. Choose an original subtle beveled treatment or stay flat.|
|L13|Medium / visual|Website note author/date/time is compact at the header’s right edge with small extra status glyphs. App has a simpler author plus ISO date, with no time/status glyphs in this fixture.|W10 → LN|Metadata density and date presentation differ. Use richer timestamps/status only where genuine source data supports them.|
|L14|Medium / visual|Website note content uses a left label column with “Type melding”, “Melding” and attachment labels. App uses bold Type/Melding/Dossier labels with a narrower left-label column in the matched1x note view.|W10 → LN|The same form metaphor has different labels and column rhythm. Choose website-like compact labels or the calmer app wording.|
|L15|Medium / deliberate app behavior|App displays a prominent Notitie openen button on each record. The website’s shown record content is already expanded, without an equivalent per-record load button in view.|W10 → LN|App loading workflow becomes visible UI. Keep explicit loading for cached records, or decide on an appropriate supported loading policy; do not merely hide the only load action.|
|L16|High / state gap|Website selected note contains a long illustrated table and attachments. Current LN shows short synthetic paragraph notes, not the same rich expanded document state.|W10 → LN|Exact table/image/attachment fidelity is **unverified**. Do not call rich content missing from this image; request a paired current rich-note state before choosing those changes.|
|L17|High / visual/semantic adaptation|Website absence graphs separate categories such as lateness/absence with red/yellow series and legends. App graphs use one brick-coloured monthly line/weekday series and a separate code total graph.|W09 → LA|Category comparison and colour semantics differ. Choose multiseries category plots only with correct available data, or keep explicit saved-registration counts.|
|L18|Medium / visual|Website graphs show axes/grid lines and scale context. App charts have no comparable y-axis or horizontal grid, using direct small values near the bottom.|W09 → LA|The chart styles and comparison aids differ. Choose restrained axes/grid/labels or the current minimal direct-label approach.|
|L19|Medium / visual/state adaptation|Website monthly graph shows an entire school-year span including zero periods. App shows only months that have saved dated registrations in this fixture.|W09 → LA|Different temporal framing. Decide whether a complete school-year axis with explicit zero/unknown distinction is wanted; never equate absent cached data with zero absences.|
|L20|Medium / visual|Website chart titles include the school year and are more compact within the frame. App chart titles are bold descriptive labels without year suffixes.|W09 → LA|Different title wording and weaker per-chart time context. Choose concise year-aware titles or current descriptions.|
|L21|Medium / visual|Website weekday plot shows compact adjacent category bars with legends. App has a single broad bar per weekday and separate small totals.|W09 → LA|The silhouette and density differ beyond sample counts. Choose grouped category bars if meaningful, or retain the simpler total bars.|
|L22|Medium / visual|Website bottom code plot has broad category bars with semantic red/yellow colors. App code bars are relatively narrow and uniformly brick coloured.|W09 → LA|Code-to-status mapping is less visually distinct. Choose genuine semantic code colours or keep a neutral original accent; do not invent code meanings.|
|L23|Medium / deliberate explanatory text|App inserts a cache-scope explanation between charts and table. No matching line is visible in the website screenshot.|W09 → LA|Adds vertical space but accurately explains incomplete local data. Keep the explanation, shorten it, or move it to an accessible info affordance.|
|L24|High / visual|Website absence table is compact and fits more short rows/years below its charts. App uses taller rows and more vertical whitespace; its circles are not established as larger in the matched1x view.|W09 → LA|Fewer registrations are visible together. Choose compact table density or current larger row targets.|
|L25|Medium / visual|Website absence dates are readable Dutch weekday/date strings. App table dates are ISO YYYY-MM-DD.|W09 → LA|Locale presentation is inconsistent with the Dutch UI. Choose natural Dutch dates while retaining an exact-date tooltip if desired.|
|L26|Medium / visual|Website code circles use semantic yellow/red and some different status symbols. App circles share one brick colour and show the letter only.|W09 → LA|Less category differentiation. Use verified code semantics if supplied, or deliberately keep a neutral badge system.|
|L27|Medium / visual/semantic adaptation|Website table columns read as date, day part, coded type/description and explanatory note. App’s last column repeats the short category code at the far right of the current rows.|W09 → LA|Different column usefulness and balance. Choose clearer separate code/status/note columns based on available fields.|
|L28|Medium / visual|Website tree frame is wider in the matched1920 view, and the main frame begins farther right. The app tree is narrower, giving more width to the note/chart workspace.|W08/W09/W10 → LN/LA|Different pane balance. Choose reference-like tree width or current content-first proportions.|
|L29|High / visual|Website chart panels occupy a larger vertical band; the app’s two top charts and full-width code chart are shallower, despite extra page/module headings above them.|W09 → LA|Different chart/table allocation. Choose taller reference-like charts or the app’s more compact plot region.|

## Deliberate differences and non-findings

- The app’s original red/brick accent, five-destination top navigation, removal of the empty global left rail, calmer Dutch, greater touch targets and chosen result thresholds were explicit user directions. They are not automatically to be reverted for screenshot closeness.
- No school logo, pupil photo, website flag artwork, plant illustration or copyrighted illustrated note content needs to be copied. Comparable original semantic artwork is a separate design choice.
- A different number of lessons, overlap pattern, results per month, task names, teachers, scores, dates, note paragraphs or absence counts is not a UI defect.
- Flags **are present** in the fresh planner at the lesson’s top-right. Earlier inside-block flag strips are obsolete evidence and are not used above.
- W04’s empty task and W10’s rich illustrated note do not have matching fresh current content states. Their exact empty/rich/file presentation remains an evidence gap.
- W33 does not show an opened report. No report-viewer resemblance claim is justified.
- Static images do not establish motion quality, keyboard behavior, working actions, real server correctness, responsive rules or contrast under every appearance. These observations do not re-run or replace functional tests.

Total:24planner findings,20task findings,30results/reports findings and29LVS findings =103 distinct review items. Some are deliberate adaptations or state gaps rather than defects. No changes were implemented during this audit.


# Messages and composer visual comparison

Audit date: 2026-11-14. These are optional choices, not implementation instructions. No app source was changed for this audit.

## Evidence and normalization

Reference aliases resolve to these exact original files:

- **W1**: `research/smartschool-ui/website/01-messages-desktop.jpg` — inbox, no selected message, 1920 × 1080; text is softened by JPEG.
- **W2**: `research/smartschool-ui/website/20-message-reader-desktop.jpg` — selected reader, 1280 × 720. This is a different viewport from W1, not a 1920-pixel image to stretch.
- **W3**: `research/smartschool-ui/website/19-composer-user-reference.png` — 1030 × 1034 user reference including browser popup chrome.

Fresh post-palette application evidence:

- **A1**: `research/visual-audit/current-1x/messages-populated.png` — 1920 × 1080 logical and physical, DPR 1.0, directly matching W1.
- **A2**: `research/visual-audit/current-1280/message-selected.png` — 1280 × 720 logical and physical, DPR 1.0, directly matching W2.
- **A3**: `research/visual-audit/current-1x/composer.png` — 1000 × 1000 logical and physical, DPR 1.0. W3 is 1030 × 1034 including browser chrome, so width is close but not identical.
- **A4**: `research/visual-audit/current/composer-recipient-picker.png`; **A5**: `research/visual-audit/current/composer-schedule.png`; **A6**: `research/visual-audit/current/composer-compact.png`; **A7**: `research/visual-audit/current/composer-compact-editor.png`. These retain the actual 125% Windows context: full composer 1055 × 1055 physical / 844 × 844 logical; compact 875 × 725 physical / 700 × 580 logical.
- The three folders' `manifest.json` files record dimensions and DPR. Synthetic captures block external jobs and report zero QML warnings.

The primary comparison uses the new 1× evidence, avoiding raw-pixel comparisons between 125% app captures and website images. App sidebar is 270 pixels, similar to the website's 270; message row pitch is about 64 pixels, also similar. Old `research/apple-polish/final-native/` images were planning evidence only. W3 browser URL/title bar is excluded from application controls. Exact font-family/weight metrics remain unavailable from images; apparent font size is described only at comparable output scale. Compact observations deliberately retain the real 125% Windows captures.

Names, message bodies, sender identity, dates, attachment names, counts and signatures differ because of synthetic data; those are not fidelity defects. Copper branding, semantic icon colors, local draft handling and removal of duplicate refresh/search/new-message controls are deliberate product choices. No fidelity score is assigned.

## Inbox and reader choices

| ID | Reference observation | Fresh application difference | Impact and optional user choice | Evidence |
| --- | --- | --- | --- | --- |
| M01 | Website content begins immediately below the magenta bar and flush against the left edge. | Gray folder pane is inset about 20 logical pixels left and 12 below the app bar; white margins frame the workspace. App bar is approximately 56 logical pixels high versus the website's 48. | Slightly less working area and a more framed desktop appearance. Choice: keep breathing room or use the website's flush panes/shorter bar. Copper rather than magenta is deliberate branding. | W1/W2; A1/A2 |
| M02 | Inbox contains indented yellow/archive custom folders, plus flag folders Groen/Geel/Rood/Blauw and Toevoegen below separators. | A flat six-folder list has no nested custom folders or colored flag section in the captured state. Large blank space follows the divider. At 1280 pixels the app rail is about 248 pixels wide versus the website’s 270; at 1920 both are about 270. | Navigation breadth differs. Choice: keep essential folders or separately scope custom folders/flags. This screenshot difference does not prove API support or absence. | W1/W2; A1/A2 |
| M03 | Drafts, Scheduled, Sent and Trash follow Inbox/custom folders. | Sent is second, Local drafts third, then Trash, Scheduled and School drafts. Local-draft explanatory text is pinned at the bottom. | Different muscle memory, with deliberate distinction between local and school drafts. Choice: retain local-first organization or rearrange the common school folders to match the website. | W1/W2; A1/A2 |
| M04 | Folder icons are compact filled illustrations (tray, pencil, clock, bin); folder counts are dark/red and near the rail's right edge. | Symbols use a mix of thin outlines, arrow and hatched/pencil-like glyphs; count is muted gray. | Less exact visual recognition. Choice: refine the existing icon set and count emphasis, while retaining distinct semantic colors rather than copying artwork. | W1/W2; A1 |
| M05 | List heading has a Sort dropdown at its right. | Heading has no visible sort control. List is about 430 logical pixels wide versus roughly 410 in W1; much of the overall split difference comes from viewport size. | Sorting access differs and list takes a slightly larger logical width. Choice: add a sort affordance if the behavior is desired; do not expand width merely to match physical screenshots. | W1/W2; A1/A2 |
| M06 | Unread row has a thin red vertical left marker and red sender; selected row is pale blue. | Unread sender is black and bold with no red strip; selected row remains pale blue. | Read/unread signaling differs. Choice: keep bold emphasis or add a separate strip/icon; selected versus unread should stay distinguishable. | W1/W2; A1/A2 |
| M07 | Small initial circles include some real profile photos. | All visible avatars are colored initials, roughly 32 logical pixels; no profile photo is demonstrated. | Basic size/pattern is similar, photo fidelity is unverified. Choice: retain initials or show available sender photos; synthetic identity is not a defect. | W1/W2; A1/A2 |
| M08 | Sender above subject, right timestamp, ellipsis truncation and occasional attachment icon; row pitch roughly 64 pixels in W2. | Same basic hierarchy and about 64-logical-pixel pitch. Bold unread names are more prominent; subjects and long names use more available list width. At matched 1280 output, app sender/subject and especially timestamp text are smaller than W2; attachment indicator is a very small paperclip-like glyph near the timestamp. | Structure is substantially retained. Choice: increase timestamp/subject readability and attachment glyph clarity if website-sized text is preferred; do not shrink the similar row pitch. Exact truncation thresholds need equal strings. | W2; A1/A2 |
| M09 | Slim vertical action rail has resize arrow above Refresh, New, reply/reply-all/forward, print/archive/download/delete, search and settings imagery. | Seven visible action icons: New, reply, reply-all, forward, copy, delete and more/task. No divider resize handle, printing/archive/download icons or local rail search/settings are visible. | Different action scope. Choice: retain the smaller app toolset or individually scope missing actions/resizing. Refresh/search consolidated in top bar and no duplicate folder New are deliberate requested changes, not bugs. | W1/W2; A1/A2 |
| M10 | Website actions are chunky colored filled icons and vertically separated groups. | App uses thinner glyphs, evenly spaced through a shorter run; two plus signs have different actions and little visible text context. | Less faithful visual grouping and potentially ambiguous plus icons. Choice: refine icon shapes/group separators or add labels/tooltips; tooltip behavior was not captured. | W2; A1/A2 |
| M11 | Empty reader centers a large blue envelope within a blank white pane. | Empty reader shows a light 'Kies een bericht' title at top left, no central envelope. | Clear text prompt versus original illustration. Choice: retain text, use an original app envelope illustration, or combine both. | W1; A1 |
| M12 | Selected reader has light subject title, recipients line, sender photo/name/date, then a rule before the body. | Same sequence, but sender uses initials and a 'Maak een antwoord' outlined AI button occupies another row before the rule. This pushes body lower. | AI action is an app extension and creates extra header height. Choice: retain its prominence or place it among contextual actions. Differences in body length are synthetic content. | W2; A2 |
| M13 | Sender row is compact and body uses dark neutral text; subject and recipients are muted gray. | Matched 1280 capture maintains light title and muted metadata, but body/title ink has a blue-gray cast. App body and sender/date text appear slightly smaller than W2; title is about 22 pixels versus roughly 24 in W2, not larger. Exact font metrics remain approximate. | Tonal/type hierarchy is close but not exact. Choice: use more neutral content ink and modestly increase body/metadata typography if closer website readability is preferred. | W2; A2 |
| M14 | Attachment line has a PDF document icon, filename and right-aligned KiB size; a separate green ZIP download-all action below. | Red 'PDF' letters replace a document icon; filename and size appear smaller than W2 at matched scale, and a small copper downward arrow ends the single line. No download-all/ZIP action appears in this one-attachment capture. | Attachment affordance and bulk action differ. Choice: refine file-type icon and download labeling; bulk-download availability cannot be concluded from this single-file state. | W2; A2 |

## Composer choices

| ID | Reference observation | Fresh application difference | Impact and optional user choice | Evidence |
| --- | --- | --- | --- | --- |
| C01 | Browser popup chrome names the school URL and has a small close X. | App-owned black header says 'Nieuw bericht' in bold with a large white rounded close button. | Clear native task title rather than browser identity. Choice: keep native chrome or visually slim it; copying URL chrome is unnecessary. | W3; A3 |
| C02 | Blue Send button and narrow dropdown form one joined split control. | Redder-copper Send and dropdown are separated by a visible gap with individually rounded corners; Send is pale when disabled in A3 and strong in A6 after recipient selection. | Split-action grouping differs; disabled versus enabled screenshots must not be treated as the same state. Choice: keep copper, optionally join the geometry. | W3; A3/A6 |
| C03 | Four counters distinguish Students, Staff, Student co-accounts and Staff co-accounts, each with a separately shaded circular number. | Counters show Main accounts, Co-accounts, Groups and Recipients; number is inline in a pill without the separate circular badge. | This is a different recipient summary model, not just styling. Choice: retain app categories or map school recipient types if desired and supported. | W3; A3 |
| C04 | Main/co-account tabs look attached to the gray form, with small top radii; tab text is regular. | Broad rounded tabs overlap the form border and use bold labels; right tab is gray. | Heavier tab emphasis. Choice: retain accessible larger targets or flatten corners/reduce weight for closer website styling. | W3; A3 |
| C05 | Gray form has compact To/Cc/Bcc/Subject rows, thin square borders and green add symbols. | Same order/alignment and green adds are retained. Fields have slightly rounded corners. At 1× the gray form is about 194 pixels tall versus roughly 188 in the website, so row density is close; app labels are visibly smaller at this output scale. | Form ordering/density is close. Choice: adjust border radii and label typography rather than compressing the form on the basis of the older 125% screenshots. | W3; A3 |
| C06 | To/Cc/Bcc fields begin at the same left column; the subject reaches a similar right edge and has no add icon. | Same basic alignment is retained. Selected recipient becomes a large removable chip plus an additional input line, increasing To-row height in compact state. | Selected recipients consume vertical space. Choice: keep readable chips or investigate inline chip wrapping; website selected-recipient state is unavailable for direct parity. | W3; A3/A6 |
| C07 | Template and Attachments are small borderless icon/text actions, right aligned, with blue pencil/paperclip accents. | Outlined rounded rectangular buttons use black line icons and bold labels; at 1× their text is smaller than the website actions. | More button-like framing but smaller text at comparable scale. Choice: use borderless secondary actions and/or increase their label size while preserving icon color distinctness. | W3; A3 |
| C08 | Menu row reads Bewerken, Opmaak, Media, Tabel, Invoegen, Beeld. | Row reads Bewerken, Opmaak, Tabel, Invoegen, Bekijken; Media is not visible. | Menu vocabulary/order differs. Choice: rename Beeld if preferred and separately scope media support; screenshot cannot establish behavior behind menus. | W3; A3/A7 |
| C09 | Font name/14px selectors use dropdown chevrons with separators. Formatting includes color/highlight choices, link/unlink and other icons. | Font and size use up/down stepper arrows, numeric 14 without px; controls are concentrated into the left portion of the row with smaller glyphs and labels than the website, simple B/I/U/A and arrow-like symbols, and fewer visible dropdown affordances. | Control vocabulary is less close to a web rich-text editor. Choice: refine selector/icon presentation; feature parity requires behavior review, not visual inference. | W3; A3/A7 |
| C10 | Alignment/list toolbar uses recognizable line icons and dropdowns for list variants. | Some alignment glyphs are thick stacked bars and list controls appear as small bullet/number plus line symbols without variant chevrons. | Different icon weight and discoverability. Choice: reuse coherent vector icons and optional dropdown affordances if those functions exist. | W3; A3/A7 |
| C11 | Editor toolbar and body form one thin bordered rectangle; body has a bottom gray strip/resize grip and occupies a large vertical region. | Toolbar and body appear as adjacent bordered surfaces; body has subtly rounded corners and no visible resize grip. In the 1× capture the body is about 397 pixels tall, versus about 368 in W3: it is not shorter. The combined toolbar is about 103 pixels high versus about 109 in W3, but its small glyphs occupy less of that space. | Editor framing and toolbar visual scale differ, with ample writing area retained. Choice: join borders/refine toolbar typography; no body-height increase is justified by these calibrated images. Resizing is a separate behavior choice. | W3; A3 |
| C12 | Reference body begins below a sizable blank area and includes a larger bold signature. | App sample starts near the body's top edge; text becomes bold after the captured formatting interaction in A4/A7. | These are content/caret-format states, not evidence of incorrect default font or lost formatting. No change recommended from these screenshots alone. | W3; A3/A4/A7 |
| C13 | Autosave footer has a refresh-like icon and explicit saved-as-draft time at bottom right. | A3 initially states local-device storage without a timestamp; A4/A6 later show a timed local-save label with circular-arrow glyph. | Status is deliberately explicit about local storage; state transition is visible. Choice: retain accurate local wording or make timestamp/status presentation closer to the reference without implying school autosave. | W3; A3/A4/A6 |
| C14 | No compact reference is supplied. | Compact composer initially shows fields and footer; editor requires scrolling. A7 shows editor after scroll, with the upper header text partly clipped at the image's top boundary. | Small-window tradeoff and a possible sticky-header/scroll framing issue; cannot call it a website mismatch. Choice: preserve scroll-first layout or investigate header clipping and a smaller field area at 700 × 580 logical size. | W3 lacks counterpart; A6/A7 |
| C15 | No recipient chooser or scheduled-send popup is visible in W3. | A4 shows a large anchored recipient result panel over the form/editor; A5 shows a centered white date/time dialog over dimmed composer with Belgium time and two actions. | App states are observable but original fidelity is ungradable. Choice: retain these; obtain corresponding website references before requesting appearance changes. | W3 evidence gap; A4/A5 |

## Preserved patterns and limits

The app retains the website's multi-pane message architecture, gray folder surface, sender/subject/date row hierarchy, circular initials, pale-blue selection, restrained white reader, sender metadata rule, inline attachment area, gray aligned recipient form, green add symbols, account tabs, multirow editor toolbar and lower-right save status. These similarities matter alongside the differences.

Not observed on the original: empty inbox, loading/error messages, recipient chooser, Send menu contents/schedule workflow, compact layout, keyboard focus, tooltips or hover. Not observed in current captures: populated custom folders, flags, multiple attachment bulk-download behavior, reader scroll extremes, sort interaction, or loading/error states. This report makes no unsupported claim about missing backend features, keyboard accessibility, menus' actual command sets or saved-content behavior.



# Settings: suggestions for a calmer, friendlier interface

Suggestions only. No Settings or other production source was changed by this audit, and no application score is assigned. The useful next step is to choose the proposals to implement. Smartschool should keep opaque surfaces and its website-like structure; none of these recommendations requires turning it into Liquid Glass or adding navigation tabs.

## What was inspected

Native app captures cover four representative contexts, not the full Cartesian matrix: Smartschool light at1600×1000/100%, Smartschool dark at760×600/135%, Liquid Glass dark at1600×1000/100%, and Liquid Glass light at760×600/135%. Fifteen overlapping top/middle/bottom captures cover every current control, plus three interaction captures. They show Language, rendering style, glass theme, color scheme, glass opacity, distortion, background, text size, accessibility switches, AI date checking, offline files, school, login and diagnostics actions. The capture palette predates the separate red-accent adjustment; these suggestions do not depend on that color.

Observed interactions: the Reduce motion switch received a real pointer press, release and reversal; its down state became true, checked state changed on release and was restored. Twenty-three real Tab presses at compact135% advanced through settings and automatically scrolled the focused controls into view. The final Tab returned to Close. The AI switch was actually disabled and off with no Gemini key. Other changes, persistence/restart, AI-enabled behavior, slider dragging, popup choice selection and frame-by-frame smoothness were not exercised. Scrolled reference positions were set by the audit harness; this is not a claim that wheel momentum was tested. No live sync, send, account change or clipboard action was performed. Preferences were isolated and automatic saving disabled.

The native run reported zero QML warnings. The manifest records exact viewport and content heights, scroll positions and interaction results: [manifest](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/manifest.json>). Apple principles below refer to the supplied apple-design skill: response, familiarity, flexibility, simplicity, agency, craft, wayfinding and grouping. Material guidance is applied to Liquid Glass; the user's flat Smartschool requirement takes precedence.

## Recommendations

### S01 — Finish the actual Dutch labels · High

**Current:** Liquid Glass shows “Reduce motion” and “Animated background (Liquid Glass)” in an otherwise Dutch panel. This is visible in both light and dark captures. Source uses those exact strings, while the translation table has different keys, “Reduced motion” and “Animated background”.

**Proposal:** Use the same calm labels in both modes: **Minder beweging**, **Bewegende achtergrond**, **Meer contrast**. Drop the parenthetical mode name when the control is already inside a Liquid Glass group. Keep English labels when English is selected.

**Benefit/principles:** Predictable language, less technical reading; familiarity, flexibility and craft. **Tradeoff:** New concise labels need a small translation-key cleanup and both-language verification, rather than adding more aliases indefinitely.

**Evidence:** [Glass light, accessibility](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-light-compact135-middle3.png>), [Glass dark, accessibility](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-dark-normal-middle1.png>).

### S02 — Stack groups when enlarged text makes the side column cramped · High

**Current:** At760/135%, Smartschool still has two columns because its panel is wider than the fixed650-unit breakpoint. “Minder beweging” and “Hoog contrast” wrap into short two-line fragments beside small switches. The appearance column also loses room.

**Proposal:** Use one column at compact width or enlarged text, based on the usable width per group rather than panel width alone. Keep the two-column layout only when both groups have comfortable reading width. Preserve20–24 units of inner padding and a consistent label/control gap; do not reduce the text to make it fit.

**Benefit/principles:** Settings read naturally at the user's chosen size; flexibility, typography and craft. **Tradeoff:** A one-column layout scrolls farther, so pair this with S07 and the shorter default appearance section in S03.

**Evidence:** [Smartschool compact top](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/smartschool-dark-compact135-top.png>), [comfortable normal layout](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/smartschool-light-normal-top.png>).

### S03 — Put everyday appearance choices before glass tuning · Medium

**Current:** Liquid Glass places two themes, light/dark, two separate percentage sliders and a background selector before text size or accessibility. Its compact content is1822 units tall in a429-unit viewport; someone looking for readability must pass several visual effects controls.

**Proposal:** Show **Stijl**, **Licht of donker**, **Tekstgrootte** and an optional small live preview first. Put glass theme, opacity, distortion and wallpaper inside a clearly named, initially closed **Glas en achtergrond aanpassen** disclosure. Every feature remains available. Keep Smartschool's much smaller set direct and flat.

**Benefit/principles:** The common path is obvious without removing expert choices; simplicity, purpose, agency and grouping. **Tradeoff:** Custom glass tuning takes one extra action. A preview adds visual area, so keep it small and static until the user changes a value.

**Evidence:** [Glass opening section](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-dark-normal-top.png>), [compact tuning section](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-light-compact135-middle1.png>), [compact lower tuning](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-light-compact135-middle2.png>).

### S04 — Group by the user's task, with fewer repeated headings · Medium

**Current:** Liquid Glass repeats “Toegankelijkheid” as both the border title and an uppercase inner heading. “Account en bestanden” contains the unrelated date checker and then another “ACCOUNT” heading. The visual nesting adds structure without making the tasks easier to find.

**Proposal:** Keep a single scrolling page with four clear groups: **Uiterlijk**, **Rust en leesbaarheid**, **Datums en AI**, **Account en bestanden**. Put Language near the top as a compact labelled row. Use one heading per group and consistent row spacing, with thin dividers or whitespace rather than nested boxes. In Smartschool keep opaque white/dark panels; in Liquid Glass keep one coherent sheet material.

**Benefit/principles:** People find the setting by what it changes; grouping, wayfinding, simplicity and material hierarchy. **Tradeoff:** One extra group heading, but less repetition and a clearer boundary between local appearance and service/account behavior.

**Evidence:** [Repeated accessibility headings](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-dark-normal-bottom.png>), [account/date-check grouping](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/smartschool-light-normal-bottom.png>).

### S05 — Explain unavailable AI beside its control · High

**Current:** Without a key, the AI switch looks much like an ordinary off switch but cannot be turned on. The explanation is a long sentence that points indirectly to login settings, farther down the same group.

**Proposal:** Show **Datums nakijken met AI**, followed by a compact status such as **Nog niet ingesteld**. Helper: **Je datums worden nu op je computer nagekeken. Voeg je Gemini-sleutel toe als je AI wilt gebruiken.** Put a direct **Gemini instellen…** action beside that explanation, using the existing setup flow. Keep local checking as the safe default. Provide a small **Wat deelt de app?** explanation whose copy is verified against the actual data sent before implementation.

**Benefit/principles:** The user understands both the unavailable state and the next step; agency, responsibility, feedback and specific labels. **Tradeoff:** Adds a contextual setup action, but avoids making a disabled switch respond like a working toggle. Do not make merely inspecting this row open setup automatically.

**Evidence:** [Unavailable AI, Smartschool](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/smartschool-dark-compact135-middle2.png>), [unavailable AI, Glass](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-light-compact135-middle4.png>), [actual disabled state](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/manifest.json>).

### S06 — Make toggle meaning and press feedback clearer · Medium

**Current:** The thumb position and green track distinguish on/off, but the pointer-down capture remains visually very close to the untouched off state even though down=true. The switches give little context for how “Minder beweging” and background animation relate.

**Proposal:** Keep the round switches and spacious full-row hit area. Add an immediate subtle track/outline change on press, then commit the value on release. Use short helper text: **Rustigere overgangen, zonder grote bewegingen.** For background motion: **Laat de achtergrond zacht bewegen.** If reduced motion overrides that animation, show that relationship clearly rather than making both states appear contradictory. Do not add redundant bounce or sound.

**Benefit/principles:** Immediate response and understandable settings; response, feedback, familiarity and reduced-motion support. **Tradeoff:** Extra helper lines take room; show them for the less obvious options, not every switch. The exact override relationship needs implementation review before promising it in copy.

**Evidence:** [Real pointer down](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/interaction-motion-down.png>), [on after release](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/interaction-motion-on.png>), [interaction results](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/manifest.json>).

### S07 — Make the long page's scrollability obvious · Medium

**Current:** The header stays visible, which is useful, but the lower content ends abruptly at the viewport edge. A scrollbar is not visually apparent in the resting captures. On compact Liquid Glass, account actions are more than three viewport lengths below the opening state.

**Proposal:** Retain the pinned title and Close button. Give overflowing content a slim, consistently visible scroll thumb and a quiet edge cue where more content continues. Avoid adding top tabs. Preserve the existing keyboard focus auto-scroll, which worked in the inspected sequence. Optionally remember the current position while the sheet remains open rather than jumping on unrelated changes.

**Benefit/principles:** People know there is more and can keep their place; wayfinding, flexibility and spatial consistency. **Tradeoff:** A persistent scrollbar adds a small amount of chrome. Use a simple solid cue in Smartschool; any Glass edge fade must preserve contrast and not hide focused controls.

**Evidence:** [Compact opening](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-light-compact135-top.png>), [compact bottom](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-light-compact135-bottom.png>), [keyboard reaching bottom and Close](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/interaction-keyboard-tab23.png>).

### S08 — State that changes are saved, without a Save-button ritual · Medium

**Current:** There is no visible save status in the inspected panel. Source schedules automatic preference saving after250ms and reports errors separately, but successful persistence was deliberately not exercised by this read-only audit.

**Proposal:** Add quiet header/footer copy **Wijzigingen worden automatisch bewaard.** After a real successful write, briefly show **Bewaard** in the same place; on failure show a persistent inline **Bewaren lukte niet. Probeer opnieuw.** Keep the current live preview and Close behavior. Do not announce “Bewaard” merely because a local slider moved.

**Benefit/principles:** Users can close confidently and understand failures; feedback, predictability and responsibility. **Tradeoff:** Needs one reliable success/failure signal from the existing save path; avoid a toast for every slider step or repetitive accessibility announcements.

**Evidence:** [Opening with no save status](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/smartschool-light-normal-top.png>); source inference from Main.qml preferenceSave and backend.py saveSettings, not a persistence test.

### S09 — Use one readable vocabulary and text-size scale · Medium

**Current:** Many all-capitals labels repeat technical terms; “Helder” names both a theme and one end of the glass slider. Text size mixes “Klein/Normaal/Groot” with “135%”. Several13px section labels do not scale with the main text, weakening hierarchy at135%.

**Proposal:** Prefer sentence case and concrete names: **Stijl**, **Licht of donker**, **Volg je computer**, **Helder of mat**, **Glaseffect**, **Achtergrond**, **Tekstgrootte**. Make size choices consistently **Klein / Normaal / Groot / Extra groot**, with 90/100/115/135% as secondary information. Scale headings and spacing with text; reserve uppercase for rare small metadata. For glass-effect controls, add a one-line explanation or tiny preview rather than relying on percentages alone.

**Benefit/principles:** Less jargon and a steadier reading hierarchy; simplicity, typography, familiarity and flexibility. **Tradeoff:** Renaming needs both-language review, and the fourth size label may wrap; its layout must gain space rather than squeezing the words.

**Evidence:** [Mixed size labels](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-light-compact135-middle2.png>), [duplicate Helder meanings](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-dark-normal-top.png>).

### S10 — Make account and support actions look like purposeful rows · Low

**Current:** Three differently sized buttons and a bare school hostname stack in the account block. The diagnostics action has almost the same emphasis as changing login details; the local-storage explanation is attached to all of them as one long paragraph.

**Proposal:** Show a compact identity row with school/username, then clearly spaced **Inloggen aanpassen…**, **Offline bestanden** and a lower-emphasis **Hulp bij vernieuwen** row containing the existing diagnostics-copy action. Keep the local-storage note close to Offline bestanden: **Je notities, pins en afgevinkte taken blijven op deze computer.** Do not hide the diagnostic feature or make setup destructive.

**Benefit/principles:** Predictable action hierarchy and relevant context; grouping, purpose, specific labels and craft. **Tradeoff:** One secondary disclosure for support details. Avoid adding icons to every row merely for decoration.

**Evidence:** [Smartschool account block](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/smartschool-light-normal-bottom.png>), [Glass account block](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/visual-audit/settings/glass-light-compact135-bottom.png>).

## Suggested order

Start with S01, S02 and S05: they address observed language, readability and unavailable-control confusion. Then decide together on S03/S04, since those change the information layout. S06–S10 are supporting polish choices. This is a proposal order, not authorization to implement.

## Source confidence and limits

The canonical graph project is C-Users-ferdi-OneDrive-Documents-ChatGPT-smarter-smartschool-planner. Coverage was checked for SettingsPanel, Sheet, GlassSwitch, LensBar, Theme, I18n, backend, Main and SmoothScroll at generation2026-11-14T15:17:19Z. All paths were metadata-changed; Main had partial ranges56,145,453. Translations was separately checked at generation2026-11-14T16:01:55Z and partial at line1. Exact current source and relied-on translation ranges were read, so no completeness claim depends on the stale or partial graph. The old similarly named graph alias was detected and not relied on.

This audit did not modify the application, test the real account, certify every accessibility state, measure animation performance or verify every persistence/error path. AI privacy copy must be verified against the actual payload before implementation. The screenshots' generated background task summary still contains fixture English because the audit changed I18n directly with saving disabled; it is not evidence of a saved-language failure. The two English switch labels inside Settings are actual current localization gaps.


# Original website reference coverage

All 35 saved originals are inventoried below. Paired core images were inspected directly. Supplemental pages were visually inspected in six labelled overview sheets; their full-size originals remain linked. No absent module was added to the app. A missing counterpart is not automatically a defect or an approved new feature.

| Original | Size | Page/state and disposition | Current evidence |
| --- | --- | --- | --- |
| [01-messages-desktop.jpg](../smartschool-ui/website/01-messages-desktop.jpg) | 1920 × 1080 | **Inbox.** M01–M14 | [messages-populated.png](current-1x/messages-populated.png) |
| [02-planner-desktop.jpg](../smartschool-ui/website/02-planner-desktop.jpg) | 1920 × 1080 | **Planner, early hours.** P01–P24 | [planner-populated.png](current-1x/planner-populated.png) |
| [03-planner-lessons-desktop.jpg](../smartschool-ui/website/03-planner-lessons-desktop.jpg) | 1920 × 1080 | **Planner, later hours.** P01–P24; different scroll/data state | [planner-populated.png](current-1x/planner-populated.png) |
| [04-task-detail-desktop.jpg](../smartschool-ui/website/04-task-detail-desktop.jpg) | 1920 × 1080 | **Task detail.** D01–D20; empty-reference versus populated fixture limitation | [task-details.png](current-1x/task-details.png) |
| [05-results-desktop.jpg](../smartschool-ui/website/05-results-desktop.jpg) | 1920 × 1080 | **Results and detail.** R01–R30 | [results-populated.png](current-1x/results-populated.png) |
| [06-reports-desktop.jpg](../smartschool-ui/website/06-reports-desktop.jpg) | 1920 × 1080 | **Reports list.** R01–R30 | [reports.png](current-1x/reports.png) |
| [07-navigation-menu-desktop.jpg](../smartschool-ui/website/07-navigation-menu-desktop.jpg) | 1920 × 1080 | **Global navigation chooser.** G01–G10; bar navigation deliberately retained | No matching app page/state |
| [08-lvs-desktop.jpg](../smartschool-ui/website/08-lvs-desktop.jpg) | 1920 × 1080 | **LVS notes overview.** L01–L29 | [lvs-populated.png](current-1x/lvs-populated.png) |
| [09-lvs-absences-desktop.jpg](../smartschool-ui/website/09-lvs-absences-desktop.jpg) | 1920 × 1080 | **LVS absences/charts.** L01–L29 | [lvs-absences.png](current-1x/lvs-absences.png) |
| [10-lvs-notes-desktop.jpg](../smartschool-ui/website/10-lvs-notes-desktop.jpg) | 1920 × 1080 | **Expanded rich LVS note.** L01–L29; exact illustrated/rich-content state unpaired | [lvs-populated.png](current-1x/lvs-populated.png) |
| [11-home-desktop.jpg](../smartschool-ui/website/11-home-desktop.jpg) | 1920 × 1080 | **Home/news dashboard.** No full counterpart: school links, campaign center and calendar columns | No matching app page/state |
| [12-documents-desktop.jpg](../smartschool-ui/website/12-documents-desktop.jpg) | 1920 × 1080 | **My documents.** No document-tree page counterpart; offline cache is a different workflow | No matching app page/state |
| [13-forms-desktop.jpg](../smartschool-ui/website/13-forms-desktop.jpg) | 1920 × 1080 | **Forms.** No counterpart; reference still shows a loading spinner, not a verified settled empty state | No matching app page/state |
| [14-forum-desktop.jpg](../smartschool-ui/website/14-forum-desktop.jpg) | 1920 × 1080 | **Forum.** No counterpart: compact legacy category/topic table with gradient section bars | No matching app page/state |
| [15-intradesk-desktop.jpg](../smartschool-ui/website/15-intradesk-desktop.jpg) | 1920 × 1080 | **Intradesk.** No counterpart: gray folder tree and recent-files empty-state workspace | No matching app page/state |
| [16-news-desktop.jpg](../smartschool-ui/website/16-news-desktop.jpg) | 1920 × 1080 | **News.** No counterpart: folder tree plus framed article and illustrative content | No matching app page/state |
| [17-online-sessions-desktop.jpg](../smartschool-ui/website/17-online-sessions-desktop.jpg) | 1920 × 1080 | **Online sessions.** No counterpart: sparse future-session heading and no-session message | No matching app page/state |
| [18-wiki-desktop.jpg](../smartschool-ui/website/18-wiki-desktop.jpg) | 1920 × 1080 | **Wiki overview.** No counterpart: recently changed card and compact wiki links | No matching app page/state |
| [19-composer-user-reference.png](../smartschool-ui/website/19-composer-user-reference.png) | 1030 × 1034 | **Composer.** C01–C15; actual native popup compared, browser chrome excluded | [composer.png](current-1x/composer.png) |
| [19-profile-desktop.jpg](../smartschool-ui/website/19-profile-desktop.jpg) | 1280 × 720 | **Profile hub.** A/S context only; no matching personal-data/privacy/account-service hub | No matching app page/state |
| [20-message-reader-desktop.jpg](../smartschool-ui/website/20-message-reader-desktop.jpg) | 1280 × 720 | **Selected message.** M01–M14, matched 1280 × 720 | [message-selected.png](current-1280/message-selected.png) |
| [21-courses-menu-desktop.jpg](../smartschool-ui/website/21-courses-menu-desktop.jpg) | 1280 × 720 | **Courses chooser.** G04; no course chooser; underlying reader provides secondary context only | No matching app page/state |
| [22-course-planner-desktop.jpg](../smartschool-ui/website/22-course-planner-desktop.jpg) | 1280 × 720 | **Course planner timeline.** No course-timeline counterpart; the global weekly timetable is a different page | No matching app page/state |
| [23-course-documents-desktop.jpg](../smartschool-ui/website/23-course-documents-desktop.jpg) | 1280 × 720 | **Course documents.** No counterpart: course rail, bordered folder rows and descriptions | No matching app page/state |
| [24-course-weblinks-desktop.jpg](../smartschool-ui/website/24-course-weblinks-desktop.jpg) | 1280 × 720 | **Course links.** No counterpart: course rail and compact globe-icon link rows | No matching app page/state |
| [25-course-exercises-desktop.jpg](../smartschool-ui/website/25-course-exercises-desktop.jpg) | 1280 × 720 | **Course exercises/Bookwidgets.** No counterpart: course rail and a compact exercise link row | No matching app page/state |
| [26-course-uploadzone-desktop.jpg](../smartschool-ui/website/26-course-uploadzone-desktop.jpg) | 1280 × 720 | **Course upload zone.** No counterpart: course rail, upload tree and separate upload canvas | No matching app page/state |
| [27-course-wiki-desktop.jpg](../smartschool-ui/website/27-course-wiki-desktop.jpg) | 1280 × 720 | **Course wiki.** No counterpart: course rail, add action and wiki list | No matching app page/state |
| [28-student-card-desktop.jpg](../smartschool-ui/website/28-student-card-desktop.jpg) | 1280 × 720 | **Student card.** T01–T04 compare upcoming-work subsection only; whole dashboard absent; washed-out capture not used for contrast | [todo-populated.png](current-1x/todo-populated.png) |
| [29-notification-settings-desktop.jpg](../smartschool-ui/website/29-notification-settings-desktop.jpg) | 1273 × 716 | **Server notification settings.** S/A context only: notification timetable, email/device controls differ from local app settings | [settings.png](current-1x/settings.png) |
| [30-manual-desktop.jpg](../smartschool-ui/website/30-manual-desktop.jpg) | 1280 × 720 | **Manual/help.** No counterpart: illustrated search/help topic hub and left navigation | No matching app page/state |
| [31-classmates-desktop.jpg](../smartschool-ui/website/31-classmates-desktop.jpg) | 1273 × 716 | **Course classmates.** No counterpart: grouped tutor/teacher/student directory in framed panels | No matching app page/state |
| [32-results-period-menu-desktop.jpg](../smartschool-ui/website/32-results-period-menu-desktop.jpg) | 1280 × 720 | **Results period menu.** R01–R30, matched 1280 × 720 | [results-period-filter.png](current-1280/results-period-filter.png) |
| [33-reports-popup-attempt-desktop.jpg](../smartschool-ui/website/33-reports-popup-attempt-desktop.jpg) | 1280 × 720 | **Attempted report opening.** Reports list remains visible; no opened website report to compare | [reports.png](current-1x/reports.png) |
| [login-desktop-2560x1440.png](../smartschool-ui/website/login-desktop-2560x1440.png) | 2560 × 1440 | **Public login.** A01–A06; native connection setup has a different purpose | [performance-light.png](setup/performance-light.png) |