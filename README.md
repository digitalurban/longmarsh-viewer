# Longmarsh Data Centre/Solar Farm Viewer

An independent, interactive 3D map of the proposed **Longmarsh Green Energy** scheme in west Norfolk (PINS ref. EN0110048): solar panels, battery storage, the data centre campus, substations, overhead lines and underground cable routes. It is meant to help residents see where each element sits relative to their own home and village through the pre-application stage. The developer's consultation ran from 15 October to 26 November 2026. The viewer now also covers the government's consultation on the draft National Policy Statement for Data Centres (open until 11.59pm on 8 January 2027), with a topic-by-topic summary of the draft and a tool that drafts answers to its 14 consultation questions (the **Data centre response** tab).

It is a static site with no build step and no API keys, so it runs on GitHub Pages as it is. The basemap is **OpenStreetMap**, and an aerial view (Esri) is one click away.

## Published facts and presumptions

Every layer is marked with one of two labels:

- **Published**: shapes and figures taken directly from the applicant's documents. These are drawn as flat, solid colours.
- **Awaiting information**: presumptions the map makes because details haven't been published yet. These are drawn with **amber hatching** and are listed in the *Awaiting* tab, together with what the applicant says is still being developed and the paragraph references.

Click any shape to see its source and status.

## What residents can do

- **Map tab**: switch each layer on or off and fly to the Western Site (data centre), the Eastern Site or Walpole. In 3D every element is drawn at its maximum height from the Scoping Report.
- **Near me tab**: enter a postcode (looked up with postcodes.io), use your location, or tap the map. You get the distance to the nearest panels, the data centre, the substations and the overhead line, plus three views:
  - **Street View facing it**: opens Google Street View at that spot, pointing towards the nearest proposed structure. This shows today's view.
  - **Stand here in 3D**: puts the camera at eye level in this map, with the proposed structures drawn in.
- **Villages tab**: 45 nearby villages, sorted by distance to the site boundary. Tap one to stand in it and look towards the scheme.
- **Facts tab**: the key numbers, heights, design commitments, timeline and how to respond.
- **Download**: the map data as GeoJSON.

## Publish it on GitHub Pages

1. Create a new repository, for example `longmarsh-viewer`.
2. Upload everything in this folder (`index.html`, `data/`, `method/`, `README.md`), keeping the folder structure.
3. In the repository, go to **Settings → Pages**, set **Source** to *Deploy from a branch*, pick `main` and `/ (root)`, then save.
4. After a minute the site is live at `https://<your-username>.github.io/longmarsh-viewer/`.

To test it on your own machine first, run `python3 -m http.server` in this folder and open `http://localhost:8000`. The data is also bundled in `data/longmarsh-data.js`, so double-clicking `index.html` works too. OpenStreetMap may refuse map tiles requested from a `file://` page, though, so use the local server or GitHub Pages to check the basemap.

## Where the shapes come from

The red site boundary is the official order-limits file published on the Planning Inspectorate's project page. The other layers come from the developer's layout plan, as described below. The traced outline agrees with the official boundary to a median of about 4 m.

The scheme's layers were extracted from the vector drawing in **Scoping Report Appendix A, Figure 1-3: Layout Plan** (rev 01, 13/10/2026). They were not hand-digitised.

1. The coloured polygons (solar, data centre and BESS zone, substations, cable corridors, biodiversity area, access track) and the red site boundary were read straight from the PDF's vector paths with PyMuPDF.
2. The figures' Ordnance Survey basemaps carry the 1 km British National Grid. The grid lines were found by a periodic line search on the embedded raster (`method/grid4.py`). The basemap turns out to be rotated by 1.0° relative to the page. Grid lines were labelled using the printed northing numbers on Figure 1-2f. This gives an exact page-to-EPSG:27700 transform for each figure (`method/geo.py`).
3. As a check, Figure 1-2f (Eastern Site) and Figure 1-3 were georeferenced independently. Their boundaries agree to a median of **2.5 m**. Areas match the report: the Walpole substation area comes out at 43.4 ha against "approximately 43 ha", and the whole site at 1,978 ha against "approximately 1,980 ha". On Esri aerial imagery the boundary follows field edges and wraps the existing Walpole substation.
4. The overhead line centrelines come from skeletonising each corridor polygon. They measure 8.1 km (West) and 7.4 km (East), against about 8 km and 7 km in the report. **Tower positions are illustrative.** They are evenly spaced (about 350 m West, 300 m East) because no tower locations have been published.

Heights are the maximum parameters from Scoping Report §4.4 and the ZTV assumptions in §10.3 and §11.4:

| Element | Max height |
|---|---|
| Solar panels | 4.5 m |
| Data centre campus, Western 400 kV substation, BESS | 25 m (up to 10 buildings, ≤70 ha footprint) |
| Eastern substation and BESS | 8 m |
| Walpole substation works | 8 m |
| Western Cable Route overhead line | 50 m towers |
| Eastern Cable Route overhead line | 35 m towers |

## Disclaimer

This is an independent, unofficial and non-commercial visualisation. It is not produced or endorsed by EPL Norfolk Limited, Evolution Power, the Planning Inspectorate, the government or any council. It is based on documents published in October 2026 and may contain errors or omissions. The scheme and its documents will change.

Map shapes are approximate. Anything marked "awaiting information" is a presumption made for this viewer. Distances are approximate. The Objections and Respond content summarises published documents and policy; it is not legal, planning or other professional advice. Check everything against the original documents before relying on it. To the extent permitted by law, no responsibility is accepted for any loss or decision arising from its use.

## Caveats

- Ground is flat in the 3D views. Terrain isn't modelled, although the Fens are close to flat.

- The applicant calls the boundary and layout **indicative**. The detailed layout, screening and planting are still being designed and will change before the DCO application, which is expected in April 2027.
- The data centre zone is drawn as a single 25 m block, which is the worst-case envelope used for the visibility assessment. It is not a building design.
- The solar zone includes areas that will end up as access tracks, buffers and planting. Panels will sit at least 30 m from homes.
- Village distances are measured from the OpenStreetMap centre point of each village. Individual properties may be closer.
- Building distances run from each OpenStreetMap building outline to the scheme areas as traced from the Scoping Report figures, so allow about 20 m either way. OpenStreetMap does not say which buildings are homes and may be missing some. Land Registry title outlines are indicative, not exact legal boundaries, and unregistered land has none.
- This is not an official project product. For the authoritative documents, go to [longmarshgreenenergy.co.uk](https://longmarshgreenenergy.co.uk) and the Planning Inspectorate's project page.

## Credits

Flood zones: Environment Agency Flood Map for Planning – Flood Zones (updated 22 October 2026), contains Environment Agency information © Environment Agency and/or database right, Open Government Licence. Farmland grades: Defra Predictive Agricultural Land Classification Map for England (2026), loaded live from Defra's map service, © Defra copyright and/or database right, Open Government Licence. SSSIs: Natural England Sites of Special Scientific Interest (England), © Natural England copyright, contains Ordnance Survey data © Crown copyright and database right, Open Government Licence. Surface water flood risk: Environment Agency Risk of Flooding from Surface Water, loaded live. Heritage: Historic England National Heritage List for England and Conservation Areas, © Historic England 2026, contains Ordnance Survey data © Crown copyright and database right 2026, Open Government Licence. SPAs, SACs, Ramsar sites and ancient woodland: © Natural England copyright, Open Government Licence. Hosted copies are simplified for display. Aerial imagery © Esri, Maxar and Earthstar Geographics. Map tiles © OpenStreetMap contributors. Lower-grade farmland within 25 km of Walpole (data/lowgrade.geojson): Defra Predictive Agricultural Land Classification Map for England, grades 3b, 4 and 5 in blocks of 5 ha or more, with areas outside SSSIs, SPAs, SACs and Ramsar sites (Natural England) calculated separately; © Defra and Natural England, Open Government Licence. Building outlines (data/buildings.geojson): © OpenStreetMap contributors, Open Database Licence, downloaded via the Overpass API on 15 November 2026; distances to the scheme areas were worked out in advance with make_buildings.py (kept in the overlays folder). Plot and garden boundaries (data/plots.geojson): HM Land Registry INSPIRE Index Polygons (King's Lynn and West Norfolk, supplied 1 November 2026), Open Government Licence. This information is subject to Crown copyright and database rights 2026 and is reproduced with the permission of HM Land Registry. The polygons (including the associated geometry, namely x, y co-ordinates) are subject to Crown copyright and database rights 2026 Ordnance Survey 100026316. Conditions: https://use-land-property-data.service.gov.uk/datasets/inspire#conditions. Only titles of up to half a hectare that contain a building are used (add_plots.py, in the overlays folder). Listed buildings with distances (data/listed.geojson): Historic England list entry points matched to the OpenStreetMap building outline they fall on (or the nearest within 15 m), with distances measured from that outline and its plot where available (add_listed.py, in the overlays folder). "National policy test: lower-grade and brownfield land near the grid connection" layer (data/alternatives.geojson): brownfield sites from councils' Brownfield Land Registers via planning.data.gov.uk (downloaded 7 December 2026, Open Government Licence; extract in method/brownfield_extract.txt, columns: km, ha, lon, lat, organisation entity, permission flag, entity), and the lower-grade farmland blocks above, with distances measured in British National Grid from the edge of the Walpole substation works to the nearest edge of each site and compared with the nearest edges of the Western Site solar, the data centre zone and the Eastern Site solar (method/build_alternatives.py). Rendering uses MapLibre GL JS 4.7.1. Postcode lookup uses postcodes.io (Open Government Licence). The scheme geometry is derived from documents published by EPL Norfolk Limited and Logika Group for consultation.
