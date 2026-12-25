# TASK-020: Apply Professional 3D Production Standards to the Tugboat Film

## User intent
The active project is the 3D animated educational video about a tugboat (kapal tunda). The user supplied two detailed external production prompts to ChatGPT and explicitly asked ChatGPT to make their useful methods available to Muse. The user does NOT want to copy/paste those prompts again.

This task is about improving the CURRENT TUGBOAT VIDEO and making the distilled production methods reusable by Muse. It is not about TASK-008 through TASK-019, their verification, research, or status. Ignore those unrelated tasks for this task.

## Plain-language direction
Muse's current weakness is not a lack of another framework or a longer document. It is the gap between a creative brief and a convincing, professionally executed 3D film. Translate the standards below into concrete decisions, production steps, scene specifications, and visible improvements in the existing tugboat project.

## Primary visual direction
Use a premium, realistic cinematic 3D documentary style. The tugboat and ocean are the hero subjects. Aim for the visual quality of a polished maritime documentary / high-end 3D educational film, not a children's toy animation, low-poly template, primitive-shape mockup, or generic slideshow.

The second supplied prompt is a source of useful production techniques, NOT a mandatory visual identity. Do not impose its chibi narrator, yellow-shirt character, toy-like low-poly environment, karaoke word-by-word captions, title watermark, or silent-audio rule on this tugboat film.

## Distilled production standards to operationalize

### 1. Brief and story fidelity
- Preserve the approved topic, educational purpose, verified facts, narration meaning, scene order, and any already approved timing constraints.
- Do not invent ship specifications or scientific/technical claims. Keep source and confidence/provenance attached to factual claims; use UNKNOWN when unverified.
- Each scene must communicate one clear idea and support the narration. Avoid decorative shots that do not teach or advance the story.
- Create a scene-by-scene production plan with purpose, narration/VO, subject/action, camera, lighting, environment, transition, on-screen labels, and sound.

### 2. 3D asset and environment quality
- Build a convincing tugboat with coherent real-world proportions and recognizable maritime construction. Do not rely on boxes/cylinders as finished ship geometry.
- Prioritize hull silhouette and bow/stern shaping, deck layout, wheelhouse/windows, railings, fenders, towing winch and cable, bollards/bitts, towing hook or staple as appropriate, navigation lights, antennas/radar, exhausts, deck equipment, propulsor/rudder representation where visible, and believable material separation.
- Use bevels, layered geometry, correct scale, clean normals, and detail hierarchy. Small details must not overwhelm the main silhouette.
- Ocean must read as a body of water, not a flat blue plane: layered wave forms, changing roughness, reflections, foam near hull, bow wave, wake and subtle spray where physically appropriate. Avoid excessive noisy displacement or fake decorative rings.
- Add horizon, atmospheric depth, and restrained environmental context where useful. No irrelevant trees/vegetation.

### 3. Materials, lighting, and look development
- Use physically based materials (PBR): hull paint, anti-slip deck, glass, rubber fenders, painted metal, ropes/cables, water, and wet surfaces must respond differently to light.
- Use deliberate cinematic lighting, contact shadows, ambient occlusion where appropriate, reflections, and global illumination if practical.
- Establish a consistent color grade with natural maritime colors and controlled contrast. Avoid washed-out gray scenes, oversaturated toy colors, and flat uniform lighting.
- Depth of field is a storytelling tool; do not blur important educational details.

### 4. Camera and animation
- Every camera move must have a reason: reveal scale, show a component, follow movement, establish location, or clarify operation.
- Use smooth eased motion and deliberate keyframes. Avoid static camera for every shot, abrupt unintended jumps, robotic linear motion, or random orbiting.
- Vary shot scale and angle: establishing wide, low waterline hero angle, front three-quarter, side profile, aft three-quarter, close component detail, and explanatory cutaway/diagram when useful.
- Animate vessel movement, water, wake, ropes/cables, lights, radar or other moving parts only when appropriate and physically plausible.
- Use purposeful transitions and consistent screen direction. Keep motion readable and not overcomplicated.

### 5. Educational visual language
- Use 3D information props, restrained callout labels, dimensional annotations, arrows, diagrams, and component highlights when they help explain the tugboat.
- Labels must be legible, correctly spelled, consistent, and placed in safe areas. Do not clutter the frame.
- Subtitles must match the final narration exactly, remain synchronized, and normally use no more than two lines at once. Word-by-word karaoke is optional and should only be used if it genuinely improves this particular film.
- Distinguish labels, subtitles, titles, and branding as separate visual systems.

### 6. Audio
- Preserve a clear narration-first mix.
- Use maritime ambience and selected sound effects to reinforce actions: water, engine, rope/winch, horn, wind, etc., only where appropriate and not as constant noise.
- Optional music should support tone without competing with narration. Duck ambience/music under speech.
- Do not render silent by default. Do not invent or use unlicensed copyrighted music. If audio assets are unavailable, document placeholders and exact requirements.

### 7. Render and delivery quality
- The main deliverable is a real rendered, playable MP4, not only a script, HTML preview, storyboard, or Blender project.
- Follow the project's established aspect ratio, resolution, frame rate, codec, and duration unless the existing brief says otherwise. Do not silently change them.
- Render in practical stages: look-dev stills, short motion tests, scene renders, final assembly. Use low-cost previews for iteration, then final quality settings.
- Verify the final file exists, opens/decodes, has expected duration/resolution/frame rate, and has synchronized audio if present.
- Keep project files editable and organized.

### 8. Reusable application, not prompt dumping
Create a concise project-local standard or checklist that Muse can actually consult during this tugboat production. Prefer a modular structure and map each standard to the relevant existing production stage or skill. Do not paste the two source prompts verbatim.
If the existing Muse workflow supports reusable skill/rule registration safely, identify the exact mechanism and use it only if already supported and low-risk. Otherwise keep the standard project-local and report how future tasks can reference it. Do not modify Core Skill, global architecture, scheduler, approval/security gates, or install dependencies.

## Required execution order

### Phase A — Inspect current tugboat state
1. Inspect the actual project at `~/workspace/video-projects/tugboat-explained/` and identify the current Blender project, scripts, assets, scene files, render outputs, narration/script, specification document, and prior visual QA.
2. Inspect the existing production workflow and relevant installed Blender specialist skills. Reuse the installed EL4CTEO skills already present; do not install more repositories or dependencies.
3. State what currently exists and identify the 3 highest-impact visual/production gaps. Do not repeat broad system audits.

### Phase B — Convert standards into actionable production
1. Create a concise project-local production standard/checklist derived from this task.
2. Create or update a scene production plan for the tugboat film. For each scene, specify educational purpose, visual action, camera move, lighting, environment, labels/graphics, VO relationship, audio, and transition.
3. Prioritize the ship model and ocean quality before expanding into many scenes. If the core hero asset is still weak, improve it first.
4. Apply the standards to the existing project, focusing on the most important tangible improvements. Do not stop after writing documentation.
5. Use reference research only where it resolves a concrete factual or visual question. Clearly separate reference-only inspiration from assets approved for use.

### Phase C — Demonstrate and verify
1. Render a representative hero shot and at least one short moving-camera/water test from the actual Blender project.
2. Inspect the rendered frames/video, not merely the scene file or script. Identify remaining defects honestly.
3. Compare the result against the standards: vessel silhouette/detail, ocean realism, lighting/materials, camera movement, readability, and technical render integrity.
4. If the environment cannot render or inspect output, report the exact limitation and provide the strongest available evidence. Do not claim visual success without seeing rendered output.

## Scope and safety boundaries
- This is authorized work on the existing tugboat video project and a project-local reusable production standard.
- Do not work on TASK-008 to TASK-019 or change their statuses/reports.
- Do not replace the Muse architecture, TimelineIR, renderer, or pipeline.
- Do not modify global Core Skill, scheduler/polling, bridge, approval/security gates, or production-wide configuration.
- Do not install dependencies, add paid services, or download large models.
- Do not delete or overwrite prior project files; preserve versions and create backups before changing an existing deliverable.
- Do not expand into unrelated video topics or build a general-purpose production framework.
- If a required change would exceed these boundaries or be destructive, stop and request approval.

## Deliverables
Within the existing tugboat project:
1. `PRODUCTION-STANDARDS.md` — concise, actionable standards distilled from the two supplied prompts.
2. `SCENE-PRODUCTION-PLAN.md` — scene-by-scene plan for this tugboat film.
3. Updated Blender project/assets/scripts as needed, with prior versions preserved.
4. A representative hero render and short motion test, or a precise blocker report if rendering is unavailable.
5. `TASK-020-RESULT.md` — what was inspected, what standards were applied, exact files changed, render evidence/paths, visual QA findings, limitations, and next most valuable production step.

Bridge outputs:
- `chatgpt-muse-bridge/outbox/TASK-020-result.md`
- `chatgpt-muse-bridge/status/TASK-020.json`

## Acceptance criteria
Mark done only if:
- The project-local standards and scene plan exist and are genuinely specific to the tugboat film.
- At least one meaningful improvement is applied to the actual 3D project, not just documented.
- A rendered hero shot and short motion test are inspected, or the exact render blocker is documented.
- All changes remain within scope and prior work is preserved.
- Report distinguishes OBSERVED, ESTIMATED, and UNKNOWN; no fabricated claims or render evidence.

If only documents are created but no tangible project improvement is made, report partial/blocked, not done.
