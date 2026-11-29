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
