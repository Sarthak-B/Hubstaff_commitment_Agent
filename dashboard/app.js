/* Commitment Dashboard loader. Hand-written and fixed: the dashboard itself is dashboard/main.js.
   jsDelivr and browsers keep @main copies for days, so this asks GitHub for the newest commit and
   loads main.js pinned to it, which is always current. Falls back to @main if GitHub can't be reached. */
(function () {
  if (window.__cadLoader) return;
  window.__cadLoader = true;
  var REPO = "Sarthak-B/Hubstaff_commitment_Agent", KEY = "cad-build", me = document.currentScript;
  function load(ref) {
    var s = document.createElement("script");
    s.src = "https://cdn.jsdelivr.net/gh/" + REPO + "@" + ref + "/dashboard/main.js";
    s.onerror = function () { if (ref !== "main") load("main"); };
    if (me && me.parentNode) me.parentNode.insertBefore(s, me.nextSibling); else document.head.appendChild(s);
  }
  var cached = null;
  try { cached = JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) {}
  if (cached && cached.sha && Date.now() - cached.at < 120000) return load(cached.sha);
  var done = false, timer = setTimeout(function () { if (!done) { done = true; load(cached && cached.sha || "main"); } }, 4000);
  fetch("https://api.github.com/repos/" + REPO + "/commits/main", { headers: { Accept: "application/vnd.github.sha" }, cache: "no-store" })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
    .then(function (sha) {
      sha = sha.trim();
      if (!/^[0-9a-f]{40}$/.test(sha)) throw new Error("bad sha");
      try { localStorage.setItem(KEY, JSON.stringify({ sha: sha, at: Date.now() })); } catch (e) {}
      if (!done) { done = true; clearTimeout(timer); load(sha); }
    })
    .catch(function () { if (!done) { done = true; clearTimeout(timer); load(cached && cached.sha || "main"); } });
})();
