// Prepara o ambiente de áudio/narração: confere ffmpeg e cria as pastas de trabalho.
import { mkdirSync, existsSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { join } from "node:path";

const raiz = join(import.meta.dirname, "..");
const pastas = ["saida/audio", "saida/audio/roteiros", "saida/audio/narracoes"];

for (const p of pastas) {
  const dir = join(raiz, p);
  if (!existsSync(dir)) mkdirSync(dir, { recursive: true });
  console.log("ok pasta:", p);
}

const ff = spawnSync("ffmpeg", ["-version"], { encoding: "utf8" });
if (ff.error || ff.status !== 0) {
  console.error("ffmpeg não encontrado no PATH. Instale com: winget install Gyan.FFmpeg");
  process.exit(1);
}
console.log("ok ffmpeg:", ff.stdout.split("\n")[0]);
console.log("Pronto: coloque roteiros em saida/audio/roteiros.");
