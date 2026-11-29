# Selected changes — implementation and verification

Implemented the user's selected G02, G09, G10, T03, A02 and A04. T01, further T04 row-density changes and A03 form reorganization remain choices. No new login page was added.

- **G02:** Account and navigation text is 14px Medium at 100%, with scaled initials. The horizontal five-destination bar remains visible; narrow windows retain its second-row layout.
- **G09:** Existing original SVG icon system now supplies coherent folder/action/editor icons instead of mixed Unicode pictograms, consistent strokes and scalable sharp rendering. The Icon wrapper has a fixed logical implicit size so raster resolution cannot expand layouts.
- **G10:** Ordinary Smartschool secondary actions use light, unboxed chrome with hover/press fill and keyboard focus. Disabled content is visibly muted. Primary/selected controls, inputs, selected recipient tokens and structural close controls remain clearly framed.
- **T03:** Missing task headings and accessibility labels, app-owned statuses/errors and generated instruction fallbacks are translated. English/Dutch switch reactively. School/user text, unknown external errors and release notes retain their original content.
- **A02:** The existing account-connection setup follows the saved app language for its title, labels, hints and dialogs. Its two-column arrangement and credential flow remain intact.
- **A04:** Password, security answer/birthday and Gemini key have independent eye buttons. They start masked, work by keyboard, preserve values/focus, do not trigger Save on Return, and remask when the window loses focus. Reveal state is not saved.

Verification:

- Native header checks at 760/1000/1600 and 100/135% text, long Dutch name, all five real navigation clicks and themed tooltips passed with no QML warnings.
- Native light/dark secondary-action checks passed: disabled clicks ignored, enabled click works, real Backtab produces a visible 2px focus outline, pointer-down feedback remains immediate, and primary/input states remain distinct.
- Fresh full-screen 1920 × 1080 captures, the actual separate composer window and compact composer/editor states are recorded in [current/manifest.json](current/manifest.json). Formatting, recipient selection, save/reopen and focused-editor visibility checks passed; zero QML warnings.
- Settings captures cover both appearances, both color schemes and normal/135% text in [settings/manifest.json](settings/manifest.json), including the corrected Dutch accessibility labels.
- Setup worker checks passed across English/Dutch, both appearances and light/dark at 135% text, with keyboard toggles, remasking and localized validation/error dialogs. Actual credential writes: zero. Evidence: [setup verification](../setup-language-reveal/verification.md).
- Parent reran the combined SVG/layout, reactive translation and setup-localization unit set: 9 passed. Worker backend/parser/language and setup/storage/process-lock runs also passed; those counts overlap and are not added together.
- Independent focused review: **8.8/10**, comparing the selected visual changes with the retained original website references. The reported close/date/token issues were corrected and verified. A suspected compact-header crop was withdrawn after viewing the unique-path final image; no unsupported height change was made.

No real sync/send/scheduled delivery/account login was performed. The executable was not rebuilt. These checks do not certify every unseen third-party error or accessibility state.
