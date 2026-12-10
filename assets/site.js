"use strict";

const byId = (id) => document.getElementById(id);
const formatNumber = new Intl.NumberFormat("ja-JP");
const formatDate = new Intl.DateTimeFormat("ja-JP", { dateStyle: "long", timeZone: "UTC" });

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text != null) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function sourceLink(url, label) {
  if (typeof url !== "string" || !url.startsWith("https://")) return null;
  const link = element("a", label);
  link.href = url;
  return link;
}

function dateText(value) {
  return typeof value === "string" ? value.replace(/\b\d{4}-\d{2}-\d{2}\b/g, (date) =>
    formatDate.format(new Date(date))) : "—";
}

function numeral(number, suffix) {
  return formatNumber.format(number) + suffix;
}

function setFigure(id, number, unit) {
  byId(id).replaceChildren(
    document.createTextNode(formatNumber.format(number)),
    element("small", unit)
  );
}

function summarize(allocations) {
  return [
    allocations.length,
    allocations.reduce((total, row) => total + row.units, 0),
    allocations.filter((row) => row.completed_units > 0).length,
    allocations.reduce((total, row) => total + row.completed_units, 0)
  ];
}

function renderSummary(allocations, municipalities, asOf) {
  const county = allocations.filter((row) => row.scope !== "熊本市資料");
  const city = allocations.filter((row) => row.scope === "熊本市資料");
  const total = summarize(allocations);
  setFigure("estate-total", total[0], "団地");
  setFigure("unit-total", total[1], "戸");
  setFigure("completed-total", total[3], "戸");
  byId("as-of").textContent = "集計基準日 " + dateText(asOf);

  const countyTotals = summarize(county);
  const cityTotals = summarize(city);
  byId("scope-summary").textContent =
    "県公表分 " + numeral(countyTotals[0], "団地・") + numeral(countyTotals[1], "戸") +
    "、熊本市資料分 " + numeral(cityTotals[0], "団地・") + numeral(cityTotals[1], "戸") + "。";

  const rows = [
    ...municipalities.filter((name) => county.some((row) => row.municipality === name))
      .map((name) => [name, summarize(county.filter((row) => row.municipality === name))]),
    ["小計（県公表分）", countyTotals],
    ["熊本市", cityTotals],
    ["掲載合計", total, "total"]
  ];
  byId("summary-rows").replaceChildren(...rows.map(([name, values, className]) => {
    const tr = element("tr", null, className);
    const heading = element("th", name);
    heading.scope = "row";
    tr.append(heading, ...values.map((value) => element("td", formatNumber.format(value), "number")));
    return tr;
  }));
}

function popupFor(site, allocations) {
  const p = site.properties;
  const container = element("div");
  container.append(
    element("strong", p.name, "popup-title"),
    element("p", [p.address, p.facility].filter(Boolean).join("　")),
    element("p", "座標の精度 " + p.coord_precision)
  );
  const list = element("ul");
  for (const row of allocations) {
    list.append(element("li",
      row.municipality + " " + numeral(row.units, "戸") +
      "・" + [row.structure, row.floors].filter(Boolean).join("／") +
      "。入居開始・予定 " + dateText(row.move_in)));
  }
  container.append(list);
  const links = element("p", null, "row-links");
  for (const link of [
    sourceLink(p.map_url, "地理院地図"),
    sourceLink(allocations[0].address_source_url, "所在地資料"),
    sourceLink(allocations[0].progress_source_url, "進捗資料")
  ].filter(Boolean)) links.append(link);
  container.append(links);
  return container;
}

function setUpMap() {
  const container = byId("map");
  if (!window.L) {
    byId("map-error").hidden = false;
    return null;
  }
  container.hidden = false;
  const map = L.map(container, { scrollWheelZoom: false, minZoom: 5, maxZoom: 18 });
  map.setView([32.59, 130.69], 10);
  L.tileLayer("https://cyberjapandata.gsi.go.jp/xyz/pale/{z}/{x}/{y}.png", {
    attribution: '背景地図 <a href="https://maps.gsi.go.jp/development/ichiran.html">国土地理院</a>',
    noWrap: true
  }).addTo(map);
  return { map, layer: L.featureGroup().addTo(map), markers: new Map() };
}

function drawMap(mapState, rows) {
  if (!mapState) return;
  const { map, layer, markers } = mapState;
  layer.clearLayers();
  markers.clear();
  const visibleSites = new Map();
  for (const row of rows) {
    if (!visibleSites.has(row.site)) visibleSites.set(row.site, []);
    visibleSites.get(row.site).push(row);
  }
  for (const [site, allocations] of visibleSites) {
    const [lon, lat] = site.geometry.coordinates;
    const p = site.properties;
    const approximate = p.coord_precision.startsWith("町字");
    const className = approximate ? "site-marker approximate" : "site-marker";
    const icon = L.divIcon({ html: "<span></span>", className, iconSize: [26, 26] });
    const title = p.name + (approximate ? "（町字代表点）" : "");
    const marker = L.marker([lat, lon], { icon, title, alt: title })
      .bindPopup(popupFor(site, allocations))
      .addTo(layer);
    marker.getElement()?.setAttribute("aria-label", title);
    markers.set(site, marker);
  }
  if (markers.size) map.fitBounds(layer.getBounds(), { padding: [28, 28], maxZoom: 14, animate: false });
}

function estateRow(row, mapState) {
  const p = row.site.properties;
  const tr = element("tr");
  const title = element("th");
  title.scope = "row";
  title.append(element("span", row.municipality, "city-label"), document.createTextNode(p.name));
  const address = element("td", p.address);
  if (p.facility) address.append(element("span", p.facility, "subvalue"));
  const number = element("td", numeral(row.units, "戸"), "number");
  const structure = element("td", row.structure || "—");
  if (row.floors) structure.append(element("span", row.floors, "subvalue"));
  const links = element("td");
  const actions = element("div", null, "row-links");
  if (mapState) {
    const button = element("button", "地図で表示", "map-action");
    button.type = "button";
    button.setAttribute("aria-label", p.name + "を地図で表示");
    button.addEventListener("click", () => {
      const marker = mapState.markers.get(row.site);
      if (!marker) return;
      byId("map").scrollIntoView({ block: "center" });
      mapState.map.setView(marker.getLatLng(), 15, { animate: false });
      marker.openPopup();
      marker.getElement()?.focus({ preventScroll: true });
    });
    actions.append(button);
  } else {
    const mapLink = sourceLink(p.map_url, "地理院地図");
    if (mapLink) actions.append(mapLink);
  }
  const documentLink = sourceLink(row.address_source_url, "所在地資料");
  if (documentLink) actions.append(documentLink);
  links.append(actions);
  tr.append(title, address, number, structure, element("td", dateText(row.move_in)), links);
  return tr;
}

function normalize(text) {
  return text.normalize("NFKC").toLocaleLowerCase("ja-JP");
}

// RFC 4180 の CSV を、見出し行をキーにしたオブジェクトの配列にする
function parseCsv(text) {
  const rows = [];
  let row = [], field = "", quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c === '"' && text[i + 1] === '"') { field += '"'; i++; }
      else if (c === '"') quoted = false;
      else field += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") { row.push(field); field = ""; }
    else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      row.push(field); rows.push(row); row = []; field = "";
    } else field += c;
  }
  if (field || row.length) { row.push(field); rows.push(row); }
  const [header, ...body] = rows.filter((r) => r.some(Boolean));
  return body.map((r) => Object.fromEntries(header.map((key, i) => [key, r[i] ?? ""])));
}

const listText = (value) => (value || "").split(";").filter(Boolean).join("／");

function showEstates([collection, estates]) {
  const sites = new Map(collection.features.map((site) => [site.properties.site_id, site]));
  const allocations = estates.map((row) => ({
    ...row,
    units: Number(row.units),
    completed_units: Number(row.units_completed),
    structure: listText(row.structure),
    floors: listText(row.floors),
    move_in: row.move_in_text,
    site: sites.get(row.site_id)
  })).filter((row) => row.site);
  allocations.sort((a, b) => a.estate_id.localeCompare(b.estate_id));
  const municipalities = [...new Set(allocations.map((row) => row.municipality))];
  renderSummary(allocations, municipalities, estates[0].as_of);

  const mapState = setUpMap();
  const municipality = byId("municipality");
  const query = byId("query");
  for (const name of municipalities) municipality.add(new Option(name, name));
  municipality.disabled = false;
  query.disabled = false;

  function render() {
    const terms = normalize(query.value).trim().split(/\s+/).filter(Boolean);
    const filtered = allocations.filter((row) => {
      if (municipality.value && row.municipality !== municipality.value) return false;
      const p = row.site.properties;
      const searchable = normalize([p.name, p.address, p.facility, row.municipality].filter(Boolean).join(" "));
      return terms.every((term) => searchable.includes(term));
    });
    byId("result-count").textContent = filtered.length ?
      numeral(filtered.length, "団地・") + numeral(summarize(filtered)[1], "戸を表示") :
      "条件に一致する団地はありません。";
    byId("estate-rows").replaceChildren(...filtered.map((row) => estateRow(row, mapState)));
    byId("estate-table").hidden = filtered.length === 0;
    byId("estate-table").parentElement.hidden = filtered.length === 0;
    drawMap(mapState, filtered);
  }

  municipality.addEventListener("change", render);
  query.addEventListener("input", render);
  byId("filters").addEventListener("submit", (event) => event.preventDefault());
  byId("filters").addEventListener("reset", () => setTimeout(render, 0));
  render();
}

function load(url, parse) {
  return fetch(url).then((response) => {
    if (!response.ok) throw new Error("Cannot load " + url + " " + response.status);
    return parse(response);
  });
}

Promise.all([
  load("data/housing-sites.geojson", (response) => response.json()),
  load("data/housing-sites.csv", (response) => response.text().then(parseCsv))
])
  .then(showEstates)
  .catch((error) => {
    byId("result-count").textContent = "団地データを表示できませんでした。「データのダウンロード」欄のREADMEリンク先で公開データをご利用ください。";
    console.error(error);
  });
