---
id: MUS-MAS
title: Mastering and loudness
skillset: music
summary: How mastering engineers finish records for streaming, CD and vinyl: loudness choices under normalisation, true peak, album sequencing, protecting the mix's identity and delivering correctly.
open_when: ["deciding how loud to master", "a master sounds worse on streaming than in the studio", "sequencing and spacing an album", "preparing a vinyl or CD master", "sending a mix to mastering"]
related: [mixing.md, arrangement-and-orchestration.md, process-finishing-and-taste.md, ../sound-design/README.md]
---

# Mastering and loudness
Mastering makes the final, translatable version of a record and the album it belongs to. Good masters are competitive; great masters accept that streaming turns loud records down, set loudness by the loudest musical moment, protect the mix's identity and treat the album as one piece. Film and TV loudness delivery lives in [../sound-design/README.md](../sound-design/README.md).

## Tier 1 · Master principles

### MUS-MAS-01 · Stop paying for loudness that normalisation takes away
**Rule:** Master for the best sound at the loudest musical moment, knowing streaming services will turn louder masters down to their reference.
**Why:** Spotify normalises to -14 LUFS integrated by default and applies negative gain to louder masters; most major services normalise. Ian Shepherd argues extra loudness gains little and costs dynamics, and that loudness should be an artistic choice. Bob Ludwig offered three versions of *Chinese Democracy* and the producers chose the least compressed.
**Apply:** Compare your master and a less-limited version after both are normalised to -14 LUFS. If the quieter one sounds better there, ship it.
**Source:** *Loudness normalization*, Spotify for Artists, [link](https://support.spotify.com/us/artists/article/loudness-normalization/) · verified ; Ian Shepherd, *How loud?*, Production Advice (2017), [link](https://productionadvice.co.uk/how-loud/) · verified ; *Loudness war*, Wikipedia, [link](https://en.wikipedia.org/wiki/Loudness_war) · secondary
**See also:** MUS-MAS-02, MUS-MIX-15

### MUS-MAS-02 · Set loudness by short-term peaks, not an integrated target
**Rule:** Keep the loudest sections of the song no louder than about -10 LUFS short-term, make those moments consistent across the record, and let the rest fall musically.
**Why:** Shepherd recommends no integrated target, since dynamic songs read quieter integrated even when their loudest moments match; following his short-term rule usually lands masters around -11 to -14 LUFS anyway.
**Apply:** Meter the loudest chorus of each track in short-term LUFS and align those, then listen to the quiet sections in context instead of pushing them up.
**Source:** Ian Shepherd, *How loud?*, Production Advice (2017), [link](https://productionadvice.co.uk/how-loud/) · verified
**See also:** MUS-MAS-04

### MUS-MAS-03 · Protect the record's identity through mastering
**Rule:** Treat the master as the last chance to keep or lose what the mix was for; offer level-matched alternatives and let the artist choose.
**Why:** Bob Ludwig's radio-friendly master of *In Utero* pleased Krist Novoselic more than Kurt Cobain, showing mastering can shift a record's character. On *Chinese Democracy* he offered three versions at different compression levels, giving the producers a real choice.
**Apply:** Deliver two or three versions differing in density, matched in loudness, with a short note on what changes between them.
**Source:** *In Utero (album)*, Wikipedia, [link](https://en.wikipedia.org/wiki/In_Utero_(album)) · secondary ; *Loudness war*, Wikipedia, [link](https://en.wikipedia.org/wiki/Loudness_war) · secondary
**See also:** MUS-MIX-04

### MUS-MAS-04 · Master the album as one piece
**Rule:** Set track order, gaps, fades and relative levels so the album flows, with quiet songs allowed to stay quiet.
**Why:** Sequencing and adjusting the silence between songs are core mastering tasks. Spotify normalises full albums together, preserving the track-to-track level relationships you set.
**Apply:** Play the album start to finish at one fixed level. Fix any track that jumps out or sinks, using the loudest moments as the anchor, and time gaps by feel, not by a fixed default.
**Source:** *Audio mastering*, Wikipedia, [link](https://en.wikipedia.org/wiki/Audio_mastering) · secondary ; Spotify for Artists, [link](https://support.spotify.com/us/artists/article/loudness-normalization/) · verified
**See also:** MUS-ARR-14, MUS-PRC

## Tier 2 · Advanced technique

### MUS-MAS-05 · Keep true peaks below the codec's ceiling
**Rule:** Keep true peak at or below -1 dBTP, and at or below -2 dBTP for masters louder than -14 LUFS.
**Why:** Spotify recommends these limits because lossy encoding creates overs that the sample peaks do not show; Shepherd also keeps true peaks no higher than -1.
**Apply:** Use a true-peak limiter or meter with oversampling. Check an encoded preview of the master if your tools allow, not only the WAV.
**Source:** Spotify for Artists, [link](https://support.spotify.com/us/artists/article/loudness-normalization/) · verified ; Ian Shepherd, Production Advice, [link](https://productionadvice.co.uk/how-loud/) · verified
**See also:** MUS-MAS-06

### MUS-MAS-06 · Know which services will not turn a quiet master up
**Rule:** Check how each target platform treats quieter masters; some only turn down, and positive gain is capped.
**Why:** Spotify limits positive gain to keep 1 dB of headroom, so soft tracks may not reach target; Shepherd notes YouTube and TIDAL may not turn quieter songs up, and he accepts a small penalty there for his loudest material.
**Apply:** If the release is mainly on a turn-down-only platform, decide consciously whether the dynamics are worth sounding slightly quieter than neighbours.
**Source:** Spotify for Artists, [link](https://support.spotify.com/us/artists/article/loudness-normalization/) · verified ; Shepherd, Production Advice, [link](https://productionadvice.co.uk/how-loud/) · verified
**See also:** MUS-MAS-01

### MUS-MAS-07 · Check the master through the "Loud" playback limiter
**Rule:** Test dynamic masters at the -11 LUFS user setting, where a playback limiter may act on them.
**Why:** Spotify's Loud mode normalises to -11 LUFS and engages a limiter at -1 dB with fast attack on soft, dynamic tracks, so very dynamic masters can be limited by the player.
**Apply:** Simulate by normalising a copy to -11 LUFS through a similar limiter and listen to drum transients and choruses.
**Source:** Spotify for Artists, [link](https://support.spotify.com/us/artists/article/loudness-normalization/) · verified
**See also:** MUS-MAS-05

### MUS-MAS-08 · Make each track survive shuffle as well as album play
**Rule:** Master each song so it sounds right alone, because playlists and shuffle normalise tracks individually.
**Why:** Spotify adjusts album tracks in shuffle and playlists one by one; an intentionally quiet interlude will be raised to target there (within limits).
**Apply:** Audition each track normalised alone, as well as in album sequence. If a quiet song only works in context, accept that or adjust.
**Source:** Spotify for Artists, [link](https://support.spotify.com/us/artists/article/loudness-normalization/) · verified
**See also:** MUS-MAS-04

### MUS-MAS-09 · Calibrate monitoring and metering together
**Rule:** Work with a calibrated monitor level tied to a consistent metering scale, so loudness decisions stay consistent across days and projects.
**Why:** Bob Katz's K-System pairs studio monitor calibration with meter ballistics so engineers make consistent-sounding records while preserving dynamic range; Katz also helped write AES streaming loudness guidelines.
**Apply:** Fix your monitor gain to a known SPL reference and do not touch it while mastering; change only the master's level.
**Source:** *K-system*, Wikipedia, [link](https://en.wikipedia.org/wiki/K-system) · secondary ; *Bob Katz*, Wikipedia, [link](https://en.wikipedia.org/wiki/Bob_Katz) · secondary
**See also:** MUS-MIX-03

### MUS-MAS-10 · Listen for clipping in the loudest sections
**Rule:** Check the densest passages for audible clipping and distortion, and compare against a cleaner version before signing off.
**Why:** Metallica's *Death Magnetic* CD clipped audibly while the cleaner Guitar Hero version sounded more dynamic, drawing criticism including from mastering engineer Ted Jensen.
**Apply:** Loop the loudest 10 seconds and back off the limiter 1 dB at a time, level-matched, until distortion disappears or the trade-off is chosen.
**Source:** *Loudness war*, Wikipedia, [link](https://en.wikipedia.org/wiki/Loudness_war) · secondary
**See also:** MUS-MAS-01

### MUS-MAS-11 · Cut a separate master for vinyl
**Rule:** Prepare vinyl masters with format limits in mind, reducing extreme dynamics and keeping low frequencies mono.
**Why:** Vinyl can need dynamic reduction and mono folding of bass to cut and play properly; each format has its own requirements.
**Apply:** Send the cutting engineer a less-limited master and talk through side lengths, sibilance and stereo bass before cutting.
**Source:** *Audio mastering*, Wikipedia, [link](https://en.wikipedia.org/wiki/Audio_mastering) · secondary
**See also:** MUS-MIX-12

### MUS-MAS-12 · Dither once, at the final reduction
**Rule:** Add dither when reducing bit depth for delivery; use triangular dither if further processing will follow, and noise shaping for the final release.
**Why:** Dither must be added before requantisation, and is typically one of the last stages of mastering to 16-bit.
**Apply:** Work at high bit depth to the end; apply one dither at the final export to 16-bit, and none on intermediate files.
**Source:** *Dither*, Wikipedia, [link](https://en.wikipedia.org/wiki/Dither) · secondary
**See also:** MUS-MAS-14

## Tier 3 · Fundamentals experts still slip on

### MUS-MAS-13 · Leave headroom and no limiter on the mix you send
**Rule:** Send mixes with peaks roughly between -3 and -10 dBFS and without hard mix-bus limiting.
**Why:** The headroom range is attributed to Bob Katz; it leaves room for mastering processing. Swedien avoided master-bus compression and limiting while recording.
**Apply:** Bounce a print without the limiter you used for client previews, and label both clearly.
**Source:** *Audio mastering*, Wikipedia, [link](https://en.wikipedia.org/wiki/Audio_mastering) · secondary ; Swedien, Sound On Sound (2009), [link](https://www.soundonsound.com/people/bruce-swedien-recording-michael-jackson) · verified
**See also:** MUS-PRO-16

### MUS-MAS-14 · Deliver complete, labelled masters with codes and a safety copy
**Rule:** Deliver one high-quality stereo master per track, ISRC codes, CD text where needed, and keep a safety copy.
**Why:** Spotify asks for one high-quality master per track; CDs need ISRC and text; a safety copy guards against loss.
**Apply:** Use a delivery checklist: file names, sample rate, bit depth, ISRC per track, gaps, fades, and where the safety copy lives.
**Source:** Spotify for Artists, [link](https://support.spotify.com/us/artists/article/loudness-normalization/) · verified ; *Audio mastering*, Wikipedia, [link](https://en.wikipedia.org/wiki/Audio_mastering) · secondary
**See also:** MUS-REC-17

### MUS-MAS-15 · Check where normalisation does not happen
**Rule:** Make sure the master also works un-normalised, because some players do no normalisation at all.
**Why:** Spotify's web player and third-party devices do not apply normalisation; one critic argues masters are still made loud for this non-normalised playback.
**Apply:** Listen once un-normalised beside a few genre peers. If yours is far quieter there, decide whether that matters for this release.
**Source:** Spotify for Artists, [link](https://support.spotify.com/us/artists/article/loudness-normalization/) · verified ; *Loudness war*, Wikipedia, [link](https://en.wikipedia.org/wiki/Loudness_war) · secondary
**See also:** MUS-MAS-06

## Self-check before you ship
- [ ] Did you compare loud and less-limited masters after normalisation?
- [ ] Are the loudest moments consistent across the album?
- [ ] Is true peak at or below -1 dBTP (or -2 if very loud)?
- [ ] Does the master keep the mix's agreed character?
- [ ] Does the album flow at one level, and does each track survive shuffle?
- [ ] Is the densest passage free of audible clipping?
- [ ] Is there a separate vinyl master if needed?
- [ ] Are ISRCs, file names, dither and a safety copy in place?

## See also
- [mixing.md](mixing.md): what mastering inherits
- [arrangement-and-orchestration.md](arrangement-and-orchestration.md): album palette (MUS-ARR-14)
- [../sound-design/README.md](../sound-design/README.md): loudness for film and TV
