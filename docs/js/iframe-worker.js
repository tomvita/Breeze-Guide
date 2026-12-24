// Search in the offline copy. A page opened from a folder may not start a Worker, so this
// gives Material's search one that runs in a hidden frame. Used only by the offline build
// (extra.polyfills in mkdocs.yml); on a web server the browser's own Worker is kept.
(function () {
  if (location.protocol !== "file:") return;
  function FrameWorker(url) {
    var self = this, waiting = [], ready = false;
    this.t = document.createDocumentFragment();
    this.addEventListener = this.t.addEventListener.bind(this.t);
    this.removeEventListener = this.t.removeEventListener.bind(this.t);
    this.dispatchEvent = this.t.dispatchEvent.bind(this.t);
    var frame = document.createElement("iframe");
    frame.hidden = true;
    frame.title = "search";
    document.body.appendChild(frame);
    var w = this.w = frame.contentWindow;
    w.document.open();
    w.document.write("<!doctype html><title>search</title><body></body>");
    w.document.close();
    // What the search script expects of a worker: postMessage goes to the page.
    w.postMessage = function (data) {
      self.dispatchEvent(new MessageEvent("message", { data: data }));
    };
    this.postMessage = function (data) {
      if (!ready) { waiting.push(data); return; }
      w.dispatchEvent(new w.MessageEvent("message", { data: data }));
    };
    this.terminate = function () { frame.remove(); };
    var s = w.document.createElement("script");
    s.src = new URL(url, location.href).href;
    s.onload = function () { ready = true; waiting.splice(0).forEach(self.postMessage); };
    s.onerror = function () { self.dispatchEvent(new Event("error")); };
    w.document.body.appendChild(s);
  }
  window.Worker = FrameWorker;
})();
