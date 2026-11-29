# Independent Apple-design and motion review

**Final bounded visual/interaction craft verdict: 8.7/10 — pass.** This scores the current requested polish, independently of unit-test totals. It does not claim pixel identity with Smartschool or certification of every Apple principle.

Scope: the current polish request, not a claim that every Apple design principle or every hidden application state has been certified. Smartschool's opaque material is an explicit user requirement and takes precedence over the skill's generic recommendation for translucent toolbars. No production source was changed by this reviewer.

Graph generation 2026-11-13T14:47:04Z was ready, but relied-on paths were metadata-changed and Main/ResultPalette partially parsed. Exact source reads were used for the relevant ranges. Claims below use source plus native screenshots and targeted interaction checks rather than graph completeness.

## Observed results

- Settings: inspected native light/dark Liquid Glass and 135% captures. The appearance/accessibility/account groups no longer paint opaque white boxes over the glass sheet. Group labels and body copy remain readable in the inspected contexts. Smartschool keeps opaque surfaces. The eight capture/property checks report zero QML warnings.
- Response: the full-width drag MouseArea is disabled in Smartschool, leaving actual top-bar buttons reachable. The native pointer test explicitly presses Search/Settings and checks the control's down state; this is stronger evidence than programmatically invoking clicked. Pointer-down colour is immediate; the small 0.97 scale settles in 120ms. Reduced motion keeps colour feedback without scale.
- Space: inspected native minimum 760x600/135% image. The taller 56-scale-unit bar and 12/20-scale-unit content insets preserve room around the page. Window controls remain visible and separated from top actions. Dense planner columns use horizontal scrolling; text does not need to be squeezed into the window.
- Continuity: the dropdown expands from y=0 in both modes, with an opaque Smartschool background. The source remains present while reveal is between zero and one. The recorded native mid-frame shows one continuous origin instead of a detached popup. Keyboard opening is immediate and does not wait for a pointer animation.
- Language: native Settings shows relaxed labels such as Uiterlijk and Alle soorten. The background in that particular fixture still has English generated text because it changes I18n directly with preference saving disabled; that screenshot alone is not evidence that the saved language path fails. Full live-picker/generated-summary verification belongs to the final integration fixture.
- Results: source uses one numeric palette for rings/row fills in both modes, with visible numbers. Below50 red,50–70 pale yellow, above70–90 green and above90 blue. Unknown grades remain neutral. Numeric and localized decimal boundary tests were added, including 90,1% after this review identified that fallback edge case.
- Planner: inspected a native compact screenshot with a visible clickable assignment flag. Source deduplicates actual assignment ids, opens existing task details and uses the lesson fallback for unavailable ids. Missing-time tasks remain available elsewhere; the UI does not fabricate calendar placement.

## Motion opportunities and gate

|Location|Today/intent|Purpose|Frequency gate|Budget/function gate|Recipe|
|---|---|---|---|---|---|
|GlassComboBox.qml|Maintain dropdown source while expanding|Spatial consistency|Tens/day: subtle only; keyboard excluded|220ms enter/160ms exit, functional origin retained|Current reveal value to1/0, OutCubic; y=0; source opacity1-reveal; no geometry motion for keyboard/reduced motion.|
|Main.qml GlobalAction|Confirm a real press|Feedback|Tens/day: near-imperceptible|120ms; does not defer click|Immediate down colour, scale0.97→1 with OutCubic; reduced motion colour only.|
|Shared Sheet|Keep arrival/dismissal understandable|Prevent jarring change|Occasional|Existing restrained200/140ms; input remains available|Retain existing opacity/small-scale path; no additional flourish.|

Rejected candidates: calendar/result chart drawing (functional data should stay still); page navigation slides (frequent navigation gains delay); inbox row staggering (readability and immediate actions win); decorative cursor/light effects (no functional purpose); additional bounce (no momentum-bearing gesture).

Verdict: the useful motion budget is small. Source-anchored dropdown continuity and immediate top-bar feedback have the highest value. These extend existing QML vocabulary rather than introducing another animation system. The final dense screenshots and scheduled-send controls have now been independently inspected; the final decision below supersedes first-pass findings.

Skipped live sends/sync, screen-reader certification and unobserved hidden states. Risks remain in incomplete offline caches and school-provided content/data, which intentionally retain their original wording.


## Final dense inspection — first pass

Inspected final-native planner, results, selected message, settings, schedule preview, To-do and compact composer images. Planner flags and the four score colour bands are visible and clear. Direct Draft reply is clearly placed near sender metadata. Settings use calm Dutch and consistent materials. All sixteen captures reported zero QML warnings, but screenshots found issues that those checks missed:

1. To-do still showed the app-owned section heading Today in a Dutch session, despite Dutch summary/dates. Reported to root for a literal translation fix.
2. Compact composer native image is 875x725 physical, but its contents appear laid out at the earlier desktop width: close button and right-edge controls are clipped, footer is absent and focused editor starts at the bottom edge. A focus flag and a mapped-position assertion are insufficient acceptance. Reported to root; final bounded score held until this is corrected and visually rechecked.

The scheduled-send preview shown in the first image uses typed date/time fields; user subsequently requested actual pickers, so that image is superseded. Server contract/source review finds an offset ISO sendDate field on the existing single-attempt form path, future/DST validation and persisted scheduling state. Thirty-eight palette/scheduling tests independently passed; this does not establish a live scheduled delivery.


## Final acceptance after corrections

Inspected the refreshed final-native captures dated 13 November 2026 at22:56, including To-do, planner, results, selected message, settings, schedule dialog and both compact composer states. Also inspected all four picker-native images: Smartschool/Liquid Glass schedule dialog and open calendar. The final native manifest records sixteen captures and zero QML warnings.

The earlier findings are resolved visually: Today is now Vandaag in the actual Dutch To-do view; the compact composer now shows its close button, full-width form/actions and persistent local-save footer, and its focused editor is fully readable above that footer. The calendar is a real month grid with selectable days, readable weekdays and month navigation. Time uses non-editable hour/minute selectors in both modes. The modal keeps the confirm/apply step separate from actual sending. Root's actual-picker checks cover local selection, invalid past time, valid application and draft resume without implicit requests.

|Review area|Score|Basis and limit|
|---|---:|---|
|Response and control reachability|9.0|Real pointer-down reaches Search/Settings; pressed state is immediate; no drag overlay intercepts Smartschool controls.|
|Motion continuity and restraint|8.7|Dropdown source retained during expansion; keyboard/reduced-motion path immediate; no decorative data motion. Frame-level smoothness under every hardware load is unmeasured.|
|Materials and contrast|8.8|Glass settings clean in inspected light/dark captures; Smartschool remains opaque; text stays legible.|
|Spacing and hierarchy|8.6|Taller bar, page insets and compact/135% content now fit; dense overlapping lessons still use truncation/tooltips.|
|Result colour clarity|8.8|Visible numeric values plus distinct pale yellow/green/blue/red bands, with dark variants and neutral unknowns.|
|Language and calm wording|8.6|Dutch controls, generated summary, dates and Vandaag heading visible; school/user text intentionally remains unchanged. Not an exhaustive audit of every remote server error.|
|Planner assignment affordance|8.7|Actual linked flags are visible, distinct from lesson fill and open existing details; crowded cells use compact flags and overflow.|
|Scheduling controls and agency|8.5|Actual calendar and time selectors in both modes; timezone explained; local choice precedes explicit final scheduling action. No real message was scheduled to certify server delivery.|

Scores are equally weighted and rounded to one decimal:8.7. Functional tests are separate evidence, not extra visual points. Independently executed38 palette/scheduling tests passed; additional root/worker native checks and manifests are recorded in the supporting artifacts. No unresolved blocker remains in the reviewed UI scope.

Skipped live sends/sync, full screen-reader certification and exhaustive hardware performance measurement. Server-backed scheduling follows the observed public Smartschool contract, but actual queued delivery was not exercised; incomplete offline data and original school wording remain practical limits.

Final material follow-up: also inspected all four refreshed picker-native images at22:58. Liquid Glass schedule title/footer now allow the rounded glass surface to remain visible, without square opaque patches; Smartschool stays opaque. Calendar day labels, month controls and hour/minute selectors remain legible and unclipped in both inspected modes. Final decision remains8.7/10 with no unresolved reviewed-scope blocker.
