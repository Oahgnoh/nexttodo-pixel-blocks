// Copy the build output to a versioned, canonically named deliverable.
// NextTodo's GitHub release flow requires the asset to be called plugin.zip,
// so that one stays; the versioned copy is for sharing and installing by file.
import { copyFileSync, readdirSync, readFileSync, unlinkSync } from "node:fs";
import { join } from "node:path";

const { version } = JSON.parse(readFileSync("plugin.json", "utf8"));
const name = `nexttodo-pixel-blocks-${version}.zip`;
const dist = "dist";

// Drop versioned packages from earlier releases so only the current one remains.
for (const file of readdirSync(dist)) {
  if (/^nexttodo-pixel-blocks-\d+\.\d+\.\d+\.zip$/.test(file) && file !== name) {
    unlinkSync(join(dist, file));
  }
}

copyFileSync(join(dist, "plugin.zip"), join(dist, name));
console.log(`Built dist/${name}`);
