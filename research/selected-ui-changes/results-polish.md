# Smartschool results refinement

Production scope: ResultsLvsView.qml only. ResultScore, palettes, backend, filtering/sorting, reports and LVS were not redesigned. New appearance/motion is guarded by the Smartschool grades state; Liquid Glass keeps its existing rendering path.

Changes:
- Result rows use8px rounding; result-only period/average popovers use8px rounding.
- Hover adds a restrained3.5% ink wash. Pointer-down immediately increases it to8%; release/hover settle uses the existing120ms OutCubic feedback vocabulary. Keyboard focus retains its strong immediate outline and selected state is exposed accessibly.
- Pointer selection updates the actual result immediately. A140ms OutCubic opacity return from92% to100% softens the detail-content change. A second selection during that fade uses the current presentation value. Keyboard selection, reduced motion, hidden/inactive state and Liquid Glass do not run the effect.
- Period/average popovers reuse GlassComboBox's custom reveal-property approach:160ms enter,120ms exit, OutCubic. Background/content opacity follows reveal; reopening during exit continues from its current value. Keyboard/reduced-motion opening is immediate.

No score value, percentage, ring sweep, table geometry or list entrance is animated. Status colours remain accurate and readable during the subtle interaction wash. This retains the app's information-first character.

Verification: tests/qml_results_polish_motion.py passed with zero QML warnings. It proves immediate exact result identity/data, an actually running detail fade, repeat selection continuity, keyboard/reduced-motion/Glass bypass,8px row radius at760×600 and135% text, period-filter correctness, instant keyboard popovers and pointer popover interruption. Eight existing palette/grade-boundary unit tests passed. No desktop captures were taken; root owns final native verification.

Graph tools returned Transport closed, so current source and motion-reference files were read directly. No live service operations were attempted.
