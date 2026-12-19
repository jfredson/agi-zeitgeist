// Serves the static site from the assets binding. Any name other than the main one
// (www, or the Sentient Horizons subdomain) is sent to agizeitgeist.com so the site has
// one address to cite.
const MAIN = "agizeitgeist.com";

// Pages taken down or moved after they were published. Each old address forwards for good (301),
// so no link breaks. The news post on the lead-author rule (amendment A37) went up on 2026-11-20,
// was retitled the same evening, and was then taken off the site on John's ruling that the rule is
// part of settling the first version of the method, not news. Its addresses, and its cards, now
// forward to the rule itself, now on the method page on keeping the record up to date (2026-12-11; it was the
// rule's entry on the amendments page until that page left the site).
const RULE = "/method/keeping-current/#pieces-written-by-several-people";
const MOVED = {
  "/news/2026-11-20-a-jointly-written-piece-now-counts-only-for-its-lead-author/": RULE,
  "/news/2026-11-20-a-jointly-written-piece-now-counts-only-for-its-lead-author-card.png": RULE,
  "/news/2026-11-20-whose-agi-forecast-is-it-when-several-people-sign-it/": RULE,
  "/news/2026-11-20-whose-agi-forecast-is-it-when-several-people-sign-it-card.png": RULE,
  // The first weekly review (amendment A38) went up on 2026-11-21 dated 2026-11-22, the weekend day
  // it was written for, and was redated the same day to 2026-11-21 on John's request.
  "/news/2026-11-22-a-checked-proof-of-the-riemann-hypothesis-and-the-week-in-ai/":
    "/news/2026-11-21-a-checked-proof-of-the-riemann-hypothesis-and-the-week-in-ai/",
  "/news/2026-11-22-a-checked-proof-of-the-riemann-hypothesis-and-the-week-in-ai-card.png":
    "/news/2026-11-21-a-checked-proof-of-the-riemann-hypothesis-and-the-week-in-ai-card.png",
  // The weekly review of 2026-12-18 went up under a title ending "and the second week of December in AI",
  // and on 2026-12-19 John shortened the title and address to the Anthropic news alone.
  "/news/2026-12-18-anthropic-says-its-ai-research-now-moves-about-twice-as-fast-and-the-second-week-of-december-in-ai/":
    "/news/2026-12-18-anthropic-says-its-ai-research-now-moves-about-twice-as-fast/",
  "/news/2026-12-18-anthropic-says-its-ai-research-now-moves-about-twice-as-fast-and-the-second-week-of-december-in-ai-card.png":
    "/news/2026-12-18-anthropic-says-its-ai-research-now-moves-about-twice-as-fast-card.png",
};

// The working documents (docs/*.md) were published under /docs/ until 2026-12-11, when they left the site for
// the repository and plain pages on how the site works took their place under /method/. Every old /docs/
// address forwards for good: a document with a matching method page goes there, and any other goes to the
// file in the repository. /docs/amendments is a small page in the site itself (site/docs/amendments/), because
// three lists it carried moved to a method page and only the browser knows which one a link asked for.
const REPO = "https://github.com/jfredson/agi-zeitgeist";
const DOCS_MOVED = {
  "": "/method/",
  "singularity-entry-definition": "/method/singularity-test/",
  "backward-test-method": "/method/singularity-test/#tried-on-the-past",
  "methodology-v2": "/method/statements/",
  "methodology": "/method/statements/",
  "codebook": "/method/statements/",
  "claims-ledger-method": "/method/leaders/",
  "tip-intake": "/method/keeping-current/#statements-i-send-in",
  "weekly-reading": "/method/keeping-current/#the-weekly-search",
  "weekly-reading-prompt": "/method/keeping-current/#the-weekly-search",
  "README": REPO + "#readme",
};

function oldDoc(pathname) {
  const rest = pathname.slice("/docs/".length).replace(/\/+$/, "").replace(/\.html$/, "");
  if (rest === "amendments") return pathname === "/docs/amendments/" ? null : "/docs/amendments/";
  if (rest in DOCS_MOVED) return DOCS_MOVED[rest];
  if (/\.[a-z0-9]+$/i.test(rest)) return `${REPO}/blob/main/docs/${rest}`; // a table or other file, as it was
  return `${REPO}/blob/main/docs/${rest}.md`;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname !== MAIN) {
      url.hostname = MAIN;
      return Response.redirect(url.toString(), 301);
    }
    const path = url.pathname.endsWith(".png") || url.pathname.endsWith("/") ? url.pathname : url.pathname + "/";
    if (url.pathname === "/docs" || url.pathname.startsWith("/docs/")) {
      const to = oldDoc(url.pathname === "/docs" ? "/docs/" : url.pathname);
      if (to) return Response.redirect(new URL(to, url.origin).toString(), 301);
    }
    if (MOVED[path]) {
      return Response.redirect(new URL(MOVED[path], url.origin).toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};
