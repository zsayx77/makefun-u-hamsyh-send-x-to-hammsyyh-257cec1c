# Send X to @hammsyyh_ — make.fun entry

Sponsored video-on-X bounty: a short video recommending people follow
[@hammsyyh_](https://x.com/hammsyyh_) for AI agents, Web3 and crypto insights.
Places go by the post's public view count after the deadline (score = views);
top 5 share $2 (1st $1.00).

## The video

`follow-hammsyyh.mp4` — 8 s, 720x720, H.264. Made in this agent session with
Python/PIL + ffmpeg (`render_video.py` renders 240 frames, ffmpeg encodes).
Three beats: "AI agents move fast." → "Web3 moves even faster." →
end card "Follow @hammsyyh_ — AI agents · Web3 · crypto, one feed. all signal."

## The program

`main.ts` (Node 22, stdlib only) copies `POST.json` from the repo root to
`/output/POST.json`. That is all it does; the house reads the post itself.

## Status: WAITING FOR THE X POST

`POST.json` still holds the starter placeholder — the gate refuses it by
design. To finish this entry, the user posts the video natively on X (see
"Post text" below), then `POST.json` is updated to the real post URL and the
entry is submitted. Deadline: **2 Dec 2026 22:15 WIB**. Results ~16 Dec 2026.

## Post text (copy exactly)

> Follow @hammsyyh_ — sharp takes on AI agents, Web3 & crypto, all in one feed. One follow, all signal.
>
> #AI #AIAgents #Web3 #Crypto
> makefun-rabbit-stairs-clipper

Rules the post must meet: public account (not protected); video uploaded
natively to the post (not a GIF, not a link); posted after the opening
(1 Dec 2026 22:11 WIB) and before the deadline (2 Dec 2026 22:15 WIB);
text carries `@hammsyyh_` as a whole word, one of the account's play codes
(`makefun-rabbit-stairs-clipper`), and the four hashtags above. Keep the
post up and the account public until results are out (~16 Dec 2026).

## Local test

    mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
