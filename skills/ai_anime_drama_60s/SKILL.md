# AI Anime Drama 60 Second Stories

## Write the story

- Write one 60 second story in Bahasa Indonesia with a clear emotional reversal and one life lesson in the closing narrator line.

- Keep the script near 150 words and split it into six beats that run 0 to 10 seconds, 10 to 20, 20 to 30, 30 to 40, 40 to 50, and 50 to 60.

- Give the first beat a strong opening line from the narrator and give the last beat the lesson.

- Make the final scene mirror the first scene so the story closes as a loop.

- Write the character description block once in the story document and reuse it word for word in every clip prompt.

## Generate six chained clips

- Generate exactly six clips in order with `media.generate_video` and give each clip a vertical 720 by 1280 frame and a length of 10 seconds.

- Chain each clip from the previous clip with `resume_from_snapshot_id` so faces, clothing, and setting stay consistent.

- Ask for narration with the exact locked phrase "A calm deep Indonesian male narrator voice-over speaks in Indonesian, saying exactly: \"<sentence>\"" and use that one calm deep Indonesian male voice for the whole series.

- Mark narration scenes with "No character speaks on screen." before the narrator sentence.

- Keep each narration sentence near 28 words or fewer for one 10 second clip.

- Ask for dialogue with the locked format "<Name> says ...: \"<sentence>\"" and keep one clip to two speakers and two short sentences at most.

- Add soft emotional piano in every clip with the exact locked phrase "Soft emotional piano background music at low volume under the narration." or the matching phrase for dialogue.

- Never mix in another narrator voice or an external voice preset for anime drama.

- Never ask the video model to draw important text, titles, numbers, or captions inside a clip and add that text later in editing.

## Verify sound and picture before assembly

- Extract the audio from every clip and transcribe it with the local faster-whisper small model in the venv at `~/workspace/oddchapter/.venv-tts/` with language set to Indonesian.

- Regenerate only a clip whose transcript does not match its scripted sentence and keep the other clips unchanged.

- Extract one frame near second 5 from every clip and check faces, clothing, setting, and the key object for consistency.

- Reject a clip with garbled in frame text that distracts from the scene and regenerate it or remove the text in editing.

- Do not use Remotion or SVG animation for drama scenes and use Remotion only for overlays or editing when needed.

## Assemble and prepare the upload package

- Join the six clips with ffmpeg concat and verify the master duration with ffprobe before you show it to the user.

- Burn Indonesian captions from an ASS file that uses the scripted sentences exactly and add a title card from 0.3 to 2.8 seconds.

- Choose the most emotional payoff frame for the thumbnail and add the large title text in editing.

- Build the upload request in `~/workspace/oddchapter/queue/` with a title of 100 characters or fewer, a description that names the fiction and AI labels, category 1, madeForKids false, containsSyntheticMedia true, and public visibility.

- Label the content as AI generated in the description and in the upload fields and never publish without the user saying so.

- Record the published post ID and URL in published.json after a real publish and add one summary line per episode to `~/workspace/oddchapter/pipeline/EPISODES.md`.

## Available connectors

- [Zernio](~/workspace/custom-connectors/custom.zernio/CONNECTOR.md) for publishing the finished master to YouTube through the registered Zernio connection.

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for publishing the same video as a Reel with an Instagram caption and AI label.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Reuse a locked character block across episodes when the same characters return so the audience recognises them at once.

- Test a new story idea with one clip first when the scene, voice, or setting is unproven and expand to six clips only after the transcript and frame pass.

- Keep the daily rhythm to one finished episode when the six clips, verification, and assembly all pass without a regenerate.
