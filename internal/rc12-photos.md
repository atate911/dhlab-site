# RC12: real photographs (Unsplash)

The generated city and founding images are replaced with real photographs from Unsplash. Photography also returns to the pages whose generated interiors were retired in RC11, plus five new places: the homepage cards, HAVEN in practice, Resources and Perspectives. The pass is in `source/rc12_photos.py`. Credits are on `/image-credits/`, linked from every footer.

Process: photos were found through the Unsplash API (key in the `UNSPLASH_ACCESS_KEY` environment variable, read only by one-off scripts and never stored in the project). Each download was registered through the API's download endpoint, as Unsplash's guidelines ask. The files are saved into the site (`public/`), cropped to 16:9 and resized to 1440×810 WebP. Use is under the Unsplash License; the credits page lists "Photo by … on Unsplash" for each photo anyway.

An earlier attempt with Wikimedia Commons was abandoned: Commons, Openverse and Flickr all rate-limited the shared outbound address.

## Selection rules
- No identifiable people. No real person should be presented as a fictional founder or employee.
- No visible brand names, and no real company premises presented as Data Haven Labs facilities.
- Captions name only the object or place, accurately. Example: the homepage hero is captioned "Dunedin Causeway, Florida", because that is where the photo was taken, even though the company is set in Melbourne.
- The founding image is captioned "Early desktop computer". It does not claim to show the company's office or its era precisely.

## Placement
- **Homepage:** Dunedin Causeway hero; technical drawing, oscilloscope and insulators on the development cards; early desktop computer in the heritage band.
- **Company:** drafting table. **Structure:** technical drawing. **Principles:** truss bridge.
- **What we do:** oscillograph and transformer insulators.
- **Convergence:** river crossing.
- **Our story / Our heritage:** early desktop computer. The five cities: New Haven Avenue in Melbourne, the Charles River Esplanade in Boston, the Arkansas River in Little Rock, the St. Johns River in Jacksonville, the Willamette River in Portland. Also a confluence and card-index cabinets.
- **Technology:** circuit board. **Applications:** rail yard. **HAVEN in practice:** inventory storage. **Development:** oscilloscope controls.
- **Resources:** library stacks. **Perspectives:** curved library shelving.

The RC-100–400 equipment renders remain generated: they depict fictional products, so no real photograph exists.


## RC13 additions
- **Narrative pages:** 13 photographs (see internal/rc13-design.md).
- **Topic pages:** seven more for Interoperability (connector panel), Roadmap (winding road), Limitations (dam spillway), Integration (bridge sections meeting), Deliverables (rolled drawings), Configuration (rotary switches) and the transition reference (curving track).
- **Still photo-free:** standards, memoranda, archive records, registers, the HAVEN layer pages and the interactive tools stay without photographs, so they read as documents.
- **Brand exception:** if the client's AI-generated portrait is ever added, its visible jacket logo is kept at the client's request, as an exception to the no-visible-brands rule. The portrait could not be transferred in this session and is not on the site.
