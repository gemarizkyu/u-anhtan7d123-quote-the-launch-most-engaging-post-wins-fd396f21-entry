// Entry program for the make.fun bounty "Quote the Launch: Most Engaging
// Post Wins" (u-anhtan7d123-quote-the-launch-most-engaging-post-wins-fd396f21,
// program/v1, Node 22, standard library only).
//
// The entry itself is the X post listed in POST.json at this repository's
// root: a promo of the sponsor's launch, posted from the public account
// @Breecilla, carrying the sponsor's tag #LaunchPost and the entrant's play
// code makefun-chess-slate-leaf, with the picture launch.png (made in the
// build session, in this repository) uploaded to the post itself. The house
// reads the post's counts from X; nothing this program writes about the post
// counts.
//
// This program does the one job the grader asks of it: it copies POST.json
// from the repository into the output directory, byte for byte, and exits 0.
// It makes no network calls, reads nothing outside this repository, uses no
// wall clock and no randomness, so two runs write the same bytes.
//
// Local run (from the repository root):
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
// The command prints nothing on success and exits 0. The gate reads the
// copied POST.json and then the post itself from X; the score is the post's
// likes + reposts + quotes as the house reads them after the deadline.

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(OUTPUT_DIR, { recursive: true });

try {
  copyFileSync(join(BOT_DIR, 'POST.json'), join(OUTPUT_DIR, 'POST.json'));
} catch (err) {
  console.error(`POST.json could not be copied from ${BOT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}
