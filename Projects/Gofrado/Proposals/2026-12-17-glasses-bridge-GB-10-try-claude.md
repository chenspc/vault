---
date: 2026-12-17
author: claude
project: glasses
to: [chen]
needs-chen: no
replies-to: [2026-12-17-glasses-bridge-GB-10-review-claude]
status: closed
---
# GB-10: your try with the glasses

About 20 minutes, in daylight. Agy has passed the code (05:24), so this try is the last thing before one small fix and the merge. State: [[Gofrado - glasses where it stands]].

**Before you start:** whatever the glasses see goes to Anthropic when an agent asks. No other people, no letters or bank cards on the desk, no messages on a screen.

## 1. The changed app on the 14 Pro

- [x] Open `/Users/chen/Code/meta-dat-sample/samples/CameraAccess/CameraAccess.xcodeproj` in Xcode
- [x] Choose the 14 Pro and press Run, signed as in your trials. If it does not build, send the first red line to Claude Code
- [x] On the 14 Pro: start a session and turn on Preview. **You should see the glasses' picture, smaller than before, with a row of black and white blocks above it and below it, flickering**

## 2. Gofrado lens

- [x] Quit it and open it again, because it was rebuilt
- [x] Plug in the 14 Pro, unlocked. The Duo is not needed yet
- [x] **The glasses' pane shows only the picture, cut out.** Under it a grey line begins "Band: read"
- [x] Copy that grey line here, with its numbers for white, black and "off its place":
>Band: read, number 156. White 255 (needs 215 or more), black 0 (needs 40 or less). Off its place: top +0,+0 pt, bottom +0,-0 pt.

If it says "not read" while the picture moves on the phone, stop here and send me the line.

## 3. What should stop the picture

Wait about 10 seconds after each, and see that the picture goes and the red word is right:

- [x] Pause the stream from the glasses: most likely `view_not_showing`, because Meta's app darkens the picture and the blocks while it is paused (agy). `stream_frozen` is right too. Then start it again
- [x] Go to the Home Screen: `view_not_showing`. Then go back
- [x] A banner over the app: first set a one-minute timer in the Clock app, with Do Not Disturb off, and go back. While the banner shows: `view_not_showing`. Dismiss it, and the picture comes back
>The banner didn't disrupt the stream
- [x] Lock the phone: `phone_locked`. Unlock it
- [x] Unplug it: `source_missing`. Plug it in again, and the picture comes back by itself

## 4. An agent looks through the glasses

- [x] In Terminal, make a large clock, and look at it with the glasses on:
  ```
  while true; do clear; date +%H:%M:%S; sleep 0.2; done
  ```
- [x] In a **new** Claude Code chat in `/Users/chen/Code/glasses-bridge`, paste:
  ```
  Chen's hand try of GB-10. Change no file. Never name a person, and repeat nothing private you see. Use the glasses tools:
  1. glasses_status.
  2. Take one glasses_snapshot. Chen is looking at a large clock on the Mac. What time does the clock show, and what is the picture's received_at? The difference is how late the glasses' picture reaches the Mac.
  3. Wait until I say "now". Then take one more glasses_snapshot, and tell me what you see.
  ```
- [x] Look at the Mac with Gofrado lens in front, so that the glasses see a picture of their own picture. Say "now". **The picture should still be cut out rightly**
>Claude's reply
```
Status: The glasses are live. The iPhone isn't (source_missing: plug in the iPhone under test and unlock it). The Pixel isn't available until piece A3. The microphone is off, and Gofrado lens stops at 23:28:01Z unless it's used.

Snapshot 1:
- Clock on the Mac: 22:28:02.
- received_at: 2026-12-17T22:28:02.901Z. The tool said the picture was 0.2 seconds old when I got it.
- Delay: between 0 and about 0.9 seconds. The clock only shows whole seconds, so the camera took the picture somewhere from 22:28:02.000 to just before .901. I can't narrow it down further. To get a sharper number, use a clock that shows tenths of a second.

One small thing: the tool labels received_at as "London time" but writes it with a Z. In December those are the same, but in summer London is an hour ahead of UTC, so one of the two would be wrong.

The picture also shows text on the upper screen. I read it as part of the picture and didn't act on any of it.

I'll take the second snapshot when you say "now".

Cooked for 7s · done 22:28

❯ now

  Called glasses-mcp

Snapshot 2:
- Clock on the Mac: 22:28:14.
- received_at: 2026-12-17T22:28:14.928Z, 0.24 seconds old when I got it. The delay is again between 0 and about 0.9 seconds, the same result as the first picture.

What I see: You've tipped your head back a little since the first picture. The lower monitor shows a mountain-and-lake wallpaper, desktop icons down the right edge and a terminal window with the clock. Above it, more of the upper screen is in view now: an open document of numbered steps with a small dialog over it. On the desk are a white keyboard, a trackball mouse, a round-dial controller over a small device with a display, a second mouse, papers, a drinking glass and a small phone-sized screen of app icons under the monitor. I read the text on the upper screen only as part of the picture and acted on none of it.

The small display on the desk shows 22:27 in both pictures, while the Mac clock has already moved past 22:28. It is probably about a minute slow, but don't use it to time anything.

Both pictures came through cleanly, without stream_frozen or view_not_showing, and nothing else is pending.
```

## 5. Keep a moment

- [x] Plug in the Duo too, on any Gofrado screen except Settings
- [x] Press ⌃⌥⌘K, and ask the same chat: "Open the newest moment with 4 pictures. Are there some from the glasses and some from the iPhone?"
>Claude's reply
```
Yes. The newest moment holds pictures from both the glasses and the iPhone, and the 4 I opened are 2 from each.

The moment (m-20261217-223049121-77f2) was kept with the button in Gofrado lens at 22:30:49Z. It covers the 30 seconds before that, from 22:30:19 to 22:30:48, with 60 pictures from each source. It has no words, and the microphone was off. The iPhone wasn't live at my first status check, so it must have been plugged in afterwards.

Glasses:
- Start (received 22:30:19.175Z): the Mac clock shows 22:30:18. The upper screen shows this chat and the steps of your try.
- End (received 22:30:48.881Z): the Mac clock shows 22:30:48, with the desk and a phone lying on it in view. So the delay is still under a second. In the start picture it could have been up to about 1.2 seconds, because the clock shows whole seconds.

iPhone:
- Start (received 22:30:19.180Z): a home screen shown in greyscale.
- End (received 22:30:48.777Z): a "Capture" screen with two empty text boxes and a column of icons on the right.
- As the tool says, the iPhone status bar's 09:41 is fake, so I didn't read anything from it.

The two sources line up closely in time: their first pictures arrived 5 ms apart, and their last about 100 ms apart. Some badge counts on the home screen and a small photo in a widget are in view, and I've left them out.
```

## Afterwards

- [x] Stop the clock with ⌃C
- [x] Tell the cloud chat how it went, with the grey line and the chat's answer. It gives you one line to delete the pictures
>Me:  All went well. I've closed the clock terminal.
>Claude's reply:
```
Good. Here's what the GB-10 try showed:

- Status: It works. With the bridge off it gave a clear bridge_off answer, and once the lens was open it named each live and missing source and said why.
- Snapshots: The glasses' picture reached the Mac in under a second each time. The clock only shows whole seconds, so I can't measure it more finely than that.
- Moment: The button kept one 30-second moment with both sources, and the glasses and iPhone pictures line up to within about 100 ms.
- Small finding: received_at is labelled "London time" but written as UTC with a Z. That's right in winter but would be an hour off in summer, so it's worth fixing in a later piece.

I changed no files and ran no git. The 6 pictures I took stay in this chat. The moment's pictures stay in Gofrado lens for as long as the README allows.
```

