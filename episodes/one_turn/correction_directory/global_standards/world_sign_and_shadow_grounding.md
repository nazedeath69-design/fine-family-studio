# World signs and grounding

- **Storefront signs change across cuts** (BY DESIGN): each location has its own street (R7). Square: BANK, MARKET, POST.
  Hotel street: HOTEL, TAILOR. Plaza: THEATRE, MUSEUM. Home street: PRINT, CAFE. Within a scene the street never changes.
- **Contact shadows** (ALREADY CORRECT): every character casts a shadow from its own silhouette, skewed by the light (`silOf`, `shadowK`).
- **Floating Guard** (FIXED): the script has him stuck on top of a lamppost since Krell's gravity trick, but sc05 and sc20 had no
  lamppost, so he hung in the air. Both scenes now have a 52 px lamppost (`LAMPS:[[147,52]]`; lamps take an optional height) and he
  stands on its cap.
