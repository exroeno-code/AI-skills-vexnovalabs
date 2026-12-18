---
name: create-reel
description: Generate a vertical short-form video with a hook, captions, Remotion
  rendering, preview, and optional publishing.
metadata: {}
---
---
name: create-reel
description: Generates a 9:16 vertical Reel with hook, captions, and renders MP4 via Remotion, then posts it.
---
# Automated Reel Generator & Publisher

When the user runs `/create-reel [topic]`:
1. **Script & Hook**: Write a 30-45 second high-retention Reel script using a strong 3-second visual/text hook.
2. **Scaffold & Render Video**: Use Remotion (1080x1920, 30fps) to build an animated vertical video with kinetic captions, clean typography, and smooth transitions. Render the final video to `./out/reel.mp4` via `npx remotion render`.
3. **Preview & Confirm**: Show me the script, caption, and hashtags, and confirm the file rendered cleanly at `./out/reel.mp4`.
4. **Publish**: Once approved (or immediately if `--auto-post` is specified), publish `./out/reel.mp4` to Instagram Reels using the configured social posting MCP or API script.
