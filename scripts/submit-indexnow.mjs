#!/usr/bin/env node
/**
 * Reads all <loc> URLs from sitemap.xml and submits them to IndexNow (Bing / ChatGPT Search).
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const HOST = "chaitanyavaddi.com";
const KEY = "63a39dbec6e2f7e0dc5a38b7f807f2a9";
const KEY_LOCATION = `https://${HOST}/${KEY}.txt`;

const sitemap = fs.readFileSync(path.join(ROOT, "sitemap.xml"), "utf8");
const urlList = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].trim());

if (!urlList.length) {
  console.error("No URLs found in sitemap.xml");
  process.exit(1);
}

const payload = {
  host: HOST,
  key: KEY,
  keyLocation: KEY_LOCATION,
  urlList,
};

const res = await fetch("https://api.indexnow.org/indexnow", {
  method: "POST",
  headers: { "Content-Type": "application/json; charset=utf-8" },
  body: JSON.stringify(payload),
});

const body = await res.text();
console.log(`IndexNow status: ${res.status} (${urlList.length} URLs submitted)`);
if (body) console.log("Response:", body);
if (res.status !== 200 && res.status !== 202) {
  process.exit(1);
}
