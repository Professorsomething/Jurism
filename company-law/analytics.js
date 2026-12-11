/* GoatCounter analytics for this subject. Privacy-friendly: no cookies, no personal data.
   To switch it on or move it, set GC_CODE to the GoatCounter site code (the "xyz" in xyz.goatcounter.com). */
(function () {
  var GC_CODE = "jurism";
  var q = [];
  window.jurismEvent = function (name, label) {
    var seg = location.pathname.split("/").filter(function (x) { return x && x !== "index.html"; });
    var path = seg.slice(-2).join("-") + "/" + name + (label ? "/" + String(label).toLowerCase().replace(/[^a-z0-9]+/g, "-") : "");
    var hit = { path: path, title: name + (label ? ": " + label : ""), event: true };
    if (window.goatcounter && window.goatcounter.count) window.goatcounter.count(hit); else q.push(hit);
  };
  if (!GC_CODE) return;
  var s = document.createElement("script");
  s.async = true;
  s.src = "https://gc.zgo.at/count.js";
  s.setAttribute("data-goatcounter", "https://" + GC_CODE + ".goatcounter.com/count");
  s.onload = function () { var t = setInterval(function () { if (window.goatcounter && window.goatcounter.count) { clearInterval(t); while (q.length) window.goatcounter.count(q.shift()); } }, 200); setTimeout(function () { clearInterval(t); }, 10000); };
  document.head.appendChild(s);
})();
