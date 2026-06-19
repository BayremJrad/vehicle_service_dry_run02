const http = require("http");
const PORT = process.env.PORT || 4500;

// In-memory vehicle store seeded with example data
let vehicles = [
  {
    id: 1,
    nickName: "The Lisa Marie",
    vin: "4M2DV11W4RDJ53329",
    make: "Mercury",
    model: "Villager",
    year: "1994",
    miles: 159864,
  },
];
let nextId = 2;

// Helper: parse JSON request body
function parseBody(req) {
  return new Promise((resolve, reject) => {
    let data = "";
    req.on("data", (chunk) => (data += chunk));
    req.on("end", () => {
      try {
        resolve(data ? JSON.parse(data) : {});
      } catch (e) {
        reject(e);
      }
    });
  });
}

// Helper: send JSON response
function send(res, status, body) {
  const payload = body === null ? "" : JSON.stringify(body);
  res.writeHead(status, { "Content-Type": "application/json" });
  res.end(payload);
}

const server = http.createServer(async (req, res) => {
  const { method } = req;
  // Strip query string for matching
  const path = req.url.split("?")[0];

  // @endpoint GET /health
  if (method === "GET" && path === "/health") {
    return send(res, 200, { status: "ok" });
  }

  // @endpoint POST /vehicles — Create a vehicle
  if (method === "POST" && path === "/vehicles") {
    let body;
    try {
      body = await parseBody(req);
    } catch {
      return send(res, 400, { message: "Invalid JSON body." });
    }
    if (!body.vin) {
      return send(res, 400, { message: "Request body missing required attribute: vin" });
    }
    const existing = vehicles.find((v) => v.vin === body.vin);
    if (existing) {
      return send(res, 409, {
        message: `Vehicle with VIN ${body.vin} already exists. Existing vehicle ID: ${existing.id}`,
      });
    }
    const vehicle = {
      id: nextId++,
      nickName: body.nickName || null,
      vin: body.vin,
      make: body.make || null,
      model: body.model || null,
      year: body.year || null,
      miles: body.miles || null,
    };
    vehicles.push(vehicle);
    return send(res, 201, vehicle);
  }

  // @endpoint GET /vehicles — Get all vehicles
  if (method === "GET" && path === "/vehicles") {
    return send(res, 200, vehicles);
  }

  // @endpoint GET /vehicles/:id — Retrieve a vehicle
  const vehicleIdMatch = path.match(/^\/vehicles\/(\d+)$/);
  if (vehicleIdMatch) {
    const id = parseInt(vehicleIdMatch[1], 10);

    if (method === "GET") {
      const vehicle = vehicles.find((v) => v.id === id);
      if (!vehicle) {
        return send(res, 404, { message: `Vehicle with id: ${id} not found.` });
      }
      return send(res, 200, vehicle);
    }

    // @endpoint PATCH /vehicles/:id — Update a vehicle
    if (method === "PATCH") {
      const vehicle = vehicles.find((v) => v.id === id);
      if (!vehicle) {
        return send(res, 404, { message: `Vehicle with id: ${id} not found.` });
      }
      let body;
      try {
        body = await parseBody(req);
      } catch {
        return send(res, 400, { message: "Bad request body." });
      }
      if (Object.keys(body).length === 0) {
        return send(res, 400, { message: "Bad request body." });
      }
      Object.assign(vehicle, body);
      return send(res, 200, vehicle);
    }

    // @endpoint DELETE /vehicles/:id — Delete a vehicle
    if (method === "DELETE") {
      const index = vehicles.findIndex((v) => v.id === id);
      if (index === -1) {
        return send(res, 404, { message: `Vehicle with id: ${id} not found.` });
      }
      vehicles.splice(index, 1);
      res.writeHead(204);
      return res.end();
    }
  }

  // 404 fallback
  send(res, 404, { error: "Endpoint not defined" });
});

server.listen(PORT, () => {
  console.log(`Mock server running on port ${PORT}`);
});