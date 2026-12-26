# @finminlove — 8-Role AI Reels Studio Pipeline

Adapted from the 8-agent production studio concept (`@seb.ai`) for `@finminlove` vertical Indian personal-finance Reels:

1. **Idea Developer:** Pulls `insights_report.json` + Indian seasonal money triggers (salary, tax, UPI, EMI, couples) to pick high-retention series topics without repeating recent themes.
2. **Scriptwriter:** Writes punchy 25–30s scripts with a concrete `₹` hook in the first 1.5s, a clear payoff, and a 1-word comment trigger (single narrator or 2-speaker mini-dialogue).
3. **Director:** Locks the visual palette, recurring host (**Ananya**), series arc (Day 1 → Day 5 cliffhangers), and pacing.
4. **Storyboard Artist:** Generates 5 cohesive vertical 9:16 editorial keyframes with a clean bottom 32% text zone (zero boxes behind text).
5. **Animator (NEW):** Turns Slide 1 (the scroll-stopping 3–5s hook) — or key hero scenes — from a still keyframe into **real AI-animated motion** instead of static zoom-only slides.
6. **Voice Director:** Generates crisp `en-IN` narration (or 2-speaker dialogue) synced tightly to every slide (`<0.05s` drift).
7. **Editor:** Assembles animated hook + slides + voiceover + typography + bottom info strip into 1080×1920 MP4s and builds the 5-panel cover preview strip.
8. **Producer (Human Approval Gate):** Audits **Story · Audio · Visuals**, shows the preview strip & sample video in chat, and waits for 1-tap approval before scheduling into `scheduled_posts.json`.
