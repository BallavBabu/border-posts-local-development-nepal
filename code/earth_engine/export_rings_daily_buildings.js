// Earth Engine export script (Code Editor). Set DRIVE_FOLDER and run in your own Earth Engine project.
// Purpose: (1) VIIRS rings re-centred on verified terminal coordinates, both monthly products;
// (2) Black Marble daily at the verified Biratnagar and Nepalgunj terminals, quality flags 0 and 1 kept separate;
// (3) Open Buildings Temporal counts on a 500 m grid over three corridors, 2016 to 2023.
// Verified coordinates (OSM, checked 2 Dec 2026):
//   biratnagar_icp: OSM way 887470557 'ICP Biratnagar' (barrier=border_control), centroid 26.383974, 87.269664
//   nepalgunj_icp: OSM way 1234519956 'Nepal Integrated Customs Office' compound, centroid 28.026557, 81.590536
//   birgunj (Sirsiya rail dry port) matches OSM node 4602705436 'Birgunj Dry Port' (27.019462, 84.849562) within 70 m
//   birgunj_icp road ICP 27.016610, 84.842770 (mapcarta, as before)

var SITES = [
 {site:'birgunj',role:'gateway_icp_2018',lon:84.849889,lat:27.020028,coord_source:'Sirsiya rail dry port (OSM node 4602705436 within 70 m)'},
 {site:'biratnagar',role:'gateway_icp_2020',lon:87.26666,lat:26.40333,coord_source:'old project point, dry-port coordinate'},
 {site:'nepalgunj',role:'gateway_icp_2024',lon:81.604611,lat:28.026806,coord_source:'old project point, highway crossing'},
 {site:'biratnagar_icp',role:'terminal_verified',lon:87.269664,lat:26.383974,coord_source:'OSM way 887470557 ICP Biratnagar'},
 {site:'nepalgunj_icp',role:'terminal_verified',lon:81.590536,lat:28.026557,coord_source:'OSM way 1234519956 Nepal Integrated Customs Office'},
 {site:'bhairahawa',role:'gateway_other',lon:83.467592,lat:27.476633,coord_source:'folder: comparison_sites.csv'},
 {site:'kakarbhitta',role:'gateway_other',lon:88.1575,lat:26.64555,coord_source:'folder: comparison_sites.csv'},
 {site:'birgunj_icp',role:'birgunj_point',lon:84.84277,lat:27.01661,coord_source:'mapcarta road ICP'},
 {site:'birgunj_old_customs',role:'birgunj_point',lon:84.8595,lat:26.99331,coord_source:'mapcarta old customs'},
 {site:'gaur',role:'minor_crossing',lon:85.27492,lat:26.7661,coord_source:'OSM Nominatim'},
 {site:'jaleshwar',role:'minor_crossing',lon:85.80009,lat:26.64919,coord_source:'OSM Nominatim'},
 {site:'malangawa',role:'minor_crossing',lon:85.55729,lat:26.85589,coord_source:'OSM Nominatim'},
 {site:'kunauli',role:'minor_crossing',lon:86.7945,lat:26.45341,coord_source:'OSM Nominatim'},
 {site:'siraha',role:'minor_crossing',lon:86.20529,lat:26.65522,coord_source:'OSM Nominatim'},
 {site:'gaddachauki',role:'minor_crossing',lon:80.12231,lat:28.9932,coord_source:'OSM Nominatim'},
 {site:'dhangadhi',role:'minor_crossing',lon:80.56702,lat:28.7033,coord_source:'OSM Nominatim'},
 {site:'bhadrapur',role:'minor_crossing',lon:88.09038,lat:26.54556,coord_source:'OSM Nominatim'},
 {site:'hetauda',role:'inland',lon:85.03266,lat:27.42959,coord_source:'OSM Nominatim'},
 {site:'butwal',role:'inland',lon:83.46577,lat:27.7004,coord_source:'OSM Nominatim'},
 {site:'itahari',role:'inland',lon:87.2749,lat:26.66225,coord_source:'OSM Nominatim'},
 {site:'lahan',role:'inland',lon:86.48125,lat:26.71439,coord_source:'OSM Nominatim'},
 {site:'kohalpur',role:'inland',lon:81.69091,lat:28.19875,coord_source:'OSM Nominatim'},
 {site:'bharatpur',role:'inland',lon:84.43017,lat:27.68119,coord_source:'OSM Nominatim'},
 {site:'damak',role:'inland',lon:87.70115,lat:26.66501,coord_source:'OSM Nominatim'},
 {site:'ghorahi',role:'inland',lon:82.48669,lat:28.03936,coord_source:'OSM Nominatim'},
 {site:'janakpur',role:'inland',lon:85.9249,lat:26.72845,coord_source:'OSM Nominatim'},
 {site:'rajbiraj',role:'inland',lon:86.74855,lat:26.5396,coord_source:'OSM Nominatim'},
 {site:'pathlaiya',role:'birgunj_corridor',lon:84.98182,lat:27.20031,coord_source:'OSM Nominatim'}];
var RING_EDGES_KM = [0, 1.5, 3, 5, 8, 10];
var DRIVE_FOLDER = 'Birgunj_EE_exports';
var nepal = ee.FeatureCollection('USDOS/LSIB/2017').filter(ee.Filter.eq('COUNTRY_NA', 'Nepal')).geometry();
function utmFor(lon) { return 'EPSG:' + (32600 + Math.floor((lon + 180) / 6) + 1); }

var ringFeatures = [];
SITES.forEach(function (s) {
  var proj = ee.Projection(utmFor(s.lon));
  var pt = ee.Geometry.Point([s.lon, s.lat]);
  for (var i = 1; i < RING_EDGES_KM.length; i++) {
    var outer = pt.buffer(RING_EDGES_KM[i] * 1000, 1);
    var ring = RING_EDGES_KM[i - 1] === 0 ? outer : outer.difference(pt.buffer(RING_EDGES_KM[i - 1] * 1000, 1), 1, proj);
    var geom = ring.intersection(nepal, ee.ErrorMargin(1), proj);
    ringFeatures.push(ee.Feature(geom, {site: s.site, role: s.role, coord_source: s.coord_source,
      centre_lon: s.lon, centre_lat: s.lat, ring_inner_km: RING_EDGES_KM[i - 1], ring_outer_km: RING_EDGES_KM[i],
      ring_area_nepal_m2: geom.area(ee.ErrorMargin(1), proj)}));
  }
});
var rings = ee.FeatureCollection(ringFeatures);

// ---------- Tasks 1a and 1b: VIIRS monthly rings, both products ----------
function viirsRows(product) {
  var viirs = ee.ImageCollection('NOAA/VIIRS/DNB/MONTHLY_V1/' + product).filterDate('2014-01-01', '2030-01-01').select(['avg_rad', 'cf_cvg']);
  var viirsProj = ee.Image(viirs.first()).select('avg_rad').projection();
  return viirs.map(function (img) {
    var rad = img.select('avg_rad'), cf = img.select('cf_cvg'), area = ee.Image.pixelArea();
    var valid = rad.mask().gt(0), clear5 = cf.gte(5).and(valid);
    var stack = ee.Image.cat([area.rename('area_total_m2'), area.updateMask(valid).rename('area_valid_m2'),
      area.updateMask(clear5).rename('area_cf5_m2'), rad.multiply(area).updateMask(valid).rename('rad_x_area_valid'),
      rad.multiply(area).updateMask(clear5).rename('rad_x_area_cf5'), cf.multiply(area).rename('cf_x_area')]).unmask(0, false);
    return stack.reduceRegions({collection: rings, reducer: ee.Reducer.sum(), crs: viirsProj, tileScale: 4})
      .map(function (f) { return f.setGeometry(null).set({month: img.date().format('YYYY-MM'), image_id: img.get('system:index'), product: product}); });
  }).flatten();
}
var VSEL = ['product','site','role','coord_source','centre_lon','centre_lat','ring_inner_km','ring_outer_km','ring_area_nepal_m2','month','image_id',
  'area_total_m2','area_valid_m2','area_cf5_m2','rad_x_area_valid','rad_x_area_cf5','cf_x_area'];
['VCMSLCFG', 'VCMCFG'].forEach(function (p) {
  Export.table.toDrive({collection: viirsRows(p), description: 'viirs_' + p + '_rings_recentred_2014_latest', folder: DRIVE_FOLDER,
    fileNamePrefix: 'viirs_' + p + '_rings_recentred_2014_latest', fileFormat: 'CSV', selectors: VSEL});
});

// ---------- Task 2: Black Marble daily, verified terminals, flags 0 and 1 separate ----------
var bmAll = ee.ImageCollection('NASA/VIIRS/002/VNP46A2').select(['DNB_BRDF_Corrected_NTL', 'Mandatory_Quality_Flag']);
var bmProj = ee.Image(bmAll.first()).select('DNB_BRDF_Corrected_NTL').projection();
var bmWindows = [
  [['biratnagar_icp', 'biratnagar', 'bhairahawa', 'kakarbhitta'], '2018-06-01', '2020-07-01', 'biratnagar_2018_2020'],
  [['nepalgunj_icp', 'nepalgunj', 'bhairahawa', 'kakarbhitta'], '2023-04-01', '2024-11-01', 'nepalgunj_2023_2024'],
  [['birgunj_icp', 'birgunj', 'birgunj_old_customs'], '2017-10-01', '2018-07-01', 'birgunj_2018_flags']];
var parts = bmWindows.map(function (w) {
  var rr = rings.filter(ee.Filter.inList('site', w[0])).filter(ee.Filter.lte('ring_outer_km', 5));
  return bmAll.filterDate(w[1], w[2]).map(function (img) {
    var ntl = img.select('DNB_BRDF_Corrected_NTL'), q = img.select('Mandatory_Quality_Flag'), area = ee.Image.pixelArea();
    var ok = ntl.mask().gt(0), f0 = q.eq(0).and(ok), f1 = q.eq(1).and(ok);
    var stack = ee.Image.cat([area.rename('area_total_m2'),
      area.updateMask(f0).rename('area_flag0_m2'), ntl.multiply(area).updateMask(f0).rename('ntl_x_area_flag0'),
      area.updateMask(f1).rename('area_flag1_m2'), ntl.multiply(area).updateMask(f1).rename('ntl_x_area_flag1')]).unmask(0, false);
    return stack.reduceRegions({collection: rr, reducer: ee.Reducer.sum(), crs: bmProj, tileScale: 4})
      .map(function (f) { return f.setGeometry(null).set({date: img.date().format('YYYY-MM-dd'), window: w[3]}); });
  }).flatten();
});
Export.table.toDrive({collection: ee.FeatureCollection(parts[0]).merge(parts[1]).merge(parts[2]),
  description: 'blackmarble_daily_verified_terminals_flags', folder: DRIVE_FOLDER,
  fileNamePrefix: 'blackmarble_daily_verified_terminals_flags', fileFormat: 'CSV',
  selectors: ['window','site','role','coord_source','centre_lon','centre_lat','ring_inner_km','ring_outer_km','ring_area_nepal_m2','date',
    'area_total_m2','area_flag0_m2','ntl_x_area_flag0','area_flag1_m2','ntl_x_area_flag1']});

// ---------- Task 3: Open Buildings Temporal on a 500 m grid, three corridors, 2016 to 2023 ----------
// Birgunj-Bara corridor (Birgunj, Sirsiya, Parwanipur, Simara, Pathlaiya); Biratnagar-Itahari corridor; Bhairahawa-Butwal corridor.
var CORRIDORS = [['birgunj_bara', [84.78, 26.97, 85.12, 27.27], 'EPSG:32645'],
                 ['biratnagar_itahari', [87.20, 26.37, 87.33, 26.70], 'EPSG:32645'],
                 ['bhairahawa_butwal', [83.38, 27.45, 83.55, 27.72], 'EPSG:32644']];
var nepalMask = ee.Image.constant(1).clip(nepal);
var cells = ee.FeatureCollection(CORRIDORS.map(function (c) {
  var box = ee.Geometry.Rectangle(c[1]);
  return box.coveringGrid(ee.Projection(c[2]), 500).map(function (f) {
    var ctr = f.geometry().centroid(1).coordinates();
    return f.set({corridor: c[0], cell_lon: ctr.get(0), cell_lat: ctr.get(1)});
  });
})).flatten();
var ob = ee.ImageCollection('GOOGLE/Research/open-buildings-temporal/v1');
var rowsOB = ee.FeatureCollection(ee.List.sequence(2016, 2023).map(function (y) {
  var start = ee.Date.fromYMD(y, 1, 1);
  var tiles = ob.filterDate(start, start.advance(1, 'year')).filterBounds(cells.geometry(ee.ErrorMargin(100)));
  var native = ee.Image(tiles.first()).select('building_fractional_count').projection();
  var fc = tiles.select('building_fractional_count').mosaic();
  var density = fc.divide(ee.Image.pixelArea().reproject(native));
  var area = ee.Image.pixelArea();
  // Scale 8 m samples the 4 m density field; counts = density x area summed, an unbiased estimate at 500 m cells.
  var stack = ee.Image.cat([density.multiply(area).rename('buildings'), area.updateMask(fc.mask()).rename('area_observed_m2'),
    area.rename('area_nepal_m2')]).unmask(0, false).updateMask(nepalMask);
  return stack.reduceRegions({collection: cells, reducer: ee.Reducer.sum(), crs: 'EPSG:3857', scale: 8, tileScale: 8})
    .map(function (f) { return f.setGeometry(null).set({year: y, tile_count: tiles.size()}); });
})).flatten();
Export.table.toDrive({collection: rowsOB, description: 'open_buildings_grid500m_corridors_2016_2023', folder: DRIVE_FOLDER,
  fileNamePrefix: 'open_buildings_grid500m_corridors_2016_2023', fileFormat: 'CSV',
  selectors: ['corridor','cell_lon','cell_lat','year','tile_count','buildings','area_observed_m2','area_nepal_m2']});

print('Rings', rings.size(), 'Grid cells', cells.size());
