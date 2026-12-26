// Calls your Flask API and returns { ok, status, data }. It never throws, so one place handles every error.
async function api(method, url, body) {
  const options = { method, headers: {} };
  if (body !== undefined) {
    options.headers["Content-Type"] = "application/json";
    options.body = JSON.stringify(body);
  }
  try {
    const res = await fetch(url, options);
    const data = await res.json().catch(() => null);
    return { ok: res.ok, status: res.status, data };
  } catch (err) {
    return { ok: false, status: 0, data: { error: "Cannot reach the server. Is it running?" } };
  }
}

// Picks a readable message from an error reply such as {"error": "..."} or {"errors": {"name": "..."}}.
function errorText(data) {
  if (data && typeof data.error === "string") return data.error;
  if (data && data.errors && typeof data.errors === "object") return Object.values(data.errors).join(" ");
  return "Something went wrong. Please try again.";
}

// Coffee Rating page (starter). Complete every TODO.
const list = document.getElementById("items");
const message = document.getElementById("message");
let items = [];

function render() {
  const sorted = [...items].sort((a, b) => b.votes - a.votes || a.name.localeCompare(b.name));
  list.replaceChildren();
  for (const item of sorted) {
    // TODO: build an <li> with the name (textContent), the vote count and a "Vote" button
    //       whose click calls vote(item.id); give the first <li> the class "leader" when it has votes
  }
}

async function loadItems() {
  // TODO: GET /items; on success store the list in items and call render(); on an error show errorText(result.data)
}

async function vote(id) {
  // TODO: POST /items/<id>/vote; on success replace that item in items with result.data
  //       (the count saved on the server, not a number counted in the browser) and call render()
}

loadItems();
