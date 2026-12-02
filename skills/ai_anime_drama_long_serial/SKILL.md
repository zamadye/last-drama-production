# Long Anime Drama Serials

## Plan the season before the episode

- Research the rising drama format before you write a concept, and base the season on that evidence.

- Plan a six episode arc before episode one, and give each episode a complete story with a thread into the next episode.

- Keep each episode 9 to 11 minutes long in 16 by 9, built from segments of six 10 second clips.

- Use about 70 percent comedy, 20 percent frustration and 10 percent tenderness, with the tender beat near the end.

- Self check every comedy draft against the anti-garing rules before you show it, and rewrite any draft that explains its own joke.

- Allow at most one verbal punchline in each clip, and make the joke change the situation.

## Lock characters and produce in segments

- Save one golden frame for every main character, and check each new clip against it for face, body, clothing and key objects.

- Write each character description block once, and reuse it word for word in every clip prompt.

- Generate one or two opening clips first for a new segment, and verify each anchor against the golden frame before the rest of the segment.

- Redo a wrong anchor before you chain from it, and never build a segment on a failed anchor.

- Chain clips strictly inside one segment, and generate the next clip only after the previous clip passes, using its snapshot so the last second and the first second match in position, gaze, action and dialogue.

- Chain at most six clips from one anchor, and re-anchor from a fresh golden frame when the chain grows long.

- Generate clips in parallel only across segments, and follow the verbatim blocks and golden frames for every parallel clip.

- Produce one segment at a time, and finish the whisper and frame checks before the next segment.

- Transcribe every clip with the local faster-whisper small model in Indonesian, and regenerate a clip whose transcript does not match its script.

- Extract one frame near second 5 from every clip, and check faces, clothing, setting and the key object.

- For the current Revisi 3 production line, require story text to come from the generated clip itself and be readable in the clip, and add no story text in editing.

- Allow only subtitles as post production text inside the video, and keep subtitles separate from story surfaces such as plaques, banners, apron embroidery and stall boards.

- Design each story text surface large and short before generation, and write the exact wording in the clip prompt.

- Reject a clip whose story text is garbled or wrong, and re-roll it within the per-clip cap instead of fixing the text in editing.

- Verify each story text surface with a 3x crop before you pass the clip, and record the surface wording with the clip result.

## Check lip sync and dialogue density before you pass a clip

- Name the speaker explicitly in every dialogue prompt, and state that only the named speaker mouth moves while speaking and the other characters keep their mouths closed and still.

- Frame dialogue on one speaker when you can, and use a close shot for a line that must land cleanly.

- Check the moving mouth on screen for every clip before you pass it, and compare it with the speaker named in the script instead of trusting the transcript alone.

- Regenerate a clip whose mouth belongs to the wrong character, and do not pass it because the words match.

- Keep each 10 second dialogue clip to at most two speakers and three short lines, and leave clear room at the end for the final punchline.

- Split a clip that needs more lines or speakers into two clips, and move the punchline to the start of the next clip when it cannot fit with room to spare.

## Open with a serial hook and an introduction

- Use a serial hook only for episode one or a trailer, and sell the whole season in that hook.

- Use an episode hook for episode two and later, and draw it only from that episode.

- Open with a striking or funny moment in the first seconds, and end the hook with an open question.

- Start the cold open at the most explosive beat of the episode, and do not start it at a calm lead in beat.

- Do not use a black text card in the first 30 seconds, and open directly on a dramatic scene with visible emotion.

- Make the intensity rise through minutes 1 to 3, and do not let it fall after the hook.

- Introduce a new main character with a freeze and a name card at the peak of a signature action, in the episode where that character first appears, except for the current Revisi 3 production line where only subtitles may be added in post and no name card may be added in editing.

- Do not reintroduce the main cast in later episodes, and give a supporting character only one repeated habit instead of a card.

- Place the channel bumper after the introduction segment, and keep the bumper short.

## Finish, package and publish

- Join the finished segments with ffmpeg concat, and verify the master duration with ffprobe before you show it to the user.

- Make the caption and the thumbnail right after the render finishes, and use the most emotional payoff frame for the thumbnail.

- Write the title around a concrete event and a twist in the episode, and do not leak the ending or the outcome in the title.

- Make the thumbnail text say something different from the title, and use a question or a contrast instead of repeating the title wording.

- Do not open the description with a recap of the previous episode, and open it with the present episode hook instead.

- Keep the native clip audio in the master, and do not replace it with an independent dubbed voice track.

- Keep music or ambience under the dialogue at all times, and add a soft piano bed at low volume under the dialogue when a stretch would otherwise be silent.

- State all schedule times in Asia Kuching time at UTC plus 8, and never quote schedule times in WIB.

- Publish only after the user approves the finished episode, and record the published post ID and URL after a real publish.

- Before you send any file through Zernio, prove the file came from the declared master version, and check its file path and SHA-256 hash and creation time against that master and check that its clips match the master version.

- Record the source file path and its hash and the master version in the send checklist before you upload, and stop the send when any check does not match.

- Cut a short version only from the current master file, and re-cut it from the current master when the existing cut came from an earlier master version.

- Remember that Zernio cannot unpublish a TikTok post, so check the source file before you send it because a wrong file cannot be pulled back after it publishes.

- Cut a short version that stops before the payoff, and add a caption call to action plus a first comment that points viewers to the full episode.

- Cut the short version in full zoom vertical format, with the 16 by 9 frame zoomed to fill 9 by 16 with no blurred background, large subtitles added through Remotion, and the caption call to action "FULL STORY CEK YOUTUBE INI", and never use the old blurred fill format.

- Set Related Video manually in YouTube Studio after the short version publishes, because no upload tool can set it.

## Available connectors

- Zernio for publishing the finished master to YouTube, TikTok and Facebook through the registered Zernio connection.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use the 60 second method in AI Anime Drama 60 Second Stories when the story fits one minute and needs only six clips.

- Test a new story idea with one clip first when the scene, voice or setting is unproven, and expand only after the transcript and frame pass.

- Keep a finished episode as a source of golden frames for the next episode, so returning characters stay consistent.
