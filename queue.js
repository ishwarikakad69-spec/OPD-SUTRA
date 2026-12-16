/* Shared Socket.IO + polling fallback client for real-time multi-device sync */

function subscribeQueueUpdates(onUpdate) {
  let socket = null;
  if (typeof io === "function") {
    try {
      socket = io();
      socket.on("queue_updated", (snapshot) => {
        if (typeof onUpdate === "function") onUpdate(snapshot);
      });
    } catch (e) {
      console.warn("Socket.IO unavailable, using polling fallback.");
    }
  }

  // Fallback polling every 8 seconds so devices remain synced even across strict proxies
  setInterval(async () => {
    try {
      const res = await fetch("/api/display/status", { headers: { Accept: "application/json" } });
      if (res.ok) {
        const data = await res.json();
        if (data.ok && typeof onUpdate === "function") onUpdate(data);
      }
    } catch (e) {
      // Ignore transient network drops
    }
  }, 8000);

  return socket;
}
