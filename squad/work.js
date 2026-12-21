/* SQUAD work list. Newest first. One line per piece of work:
   service: "influencer" | "production" | "monthly" | "branding"
   link:    YouTube, Instagram, TikTok, Vimeo, Google Drive video, or a direct .mp4 / image
   title, client: text on the card      thumb: cover image, e.g. "assets/work/name.jpg" (YouTube covers are automatic)
   wide: true for a horizontal video (YouTube and Vimeo are wide unless wide:false)
   photos: true for a photo post (no play icon)
   brand: name of a brand; all its pieces open together as one tight grid, 3 per row
   strip: 1-6 picks which pieces show in the preview while the service is closed (stripThumb: a taller crop for it)
   Example: {service:"production", title:"Summer launch", client:"Brand", link:"https://youtu.be/XXXXXXXXXXX"},
*/
window.SQUAD_WORK = [
  {service:"production", title:"Brand video", client:"KidZania x AKTI by Zahra", link:"https://www.instagram.com/reel/Da5jyE8ArBo/", thumb:"assets/work/kidzania-akti.jpg"},
  {service:"production", title:"AI film", client:"SQUAD Productions", link:"https://www.instagram.com/reel/DfULxiOtfm8/", thumb:"assets/work/ai-film.jpg"},
  {service:"production", title:"Real estate campaign", client:"AKTI by Zahra", link:"https://www.instagram.com/p/DauuNNeAFzw/", thumb:"assets/work/akti-campaign.jpg"},
  {service:"production", title:"Lifestyle shoot", client:"MOR Developments", link:"https://www.instagram.com/p/Dd6dMmEALnq/", thumb:"assets/work/mor-lifestyle.jpg", photos:true},
  {service:"production", title:"Video editing", client:"SQUAD Productions", link:"https://www.instagram.com/reel/DeBz-I0AEZV/", thumb:"assets/work/video-editing.jpg"},
  {service:"branding", brand:"SQUAD Apparels", title:"The Last Supper campaign, left", link:"https://www.instagram.com/p/DSGNISziJfH/", thumb:"assets/work/apparels-supper-1.jpg", photos:true},
  {service:"branding", brand:"SQUAD Apparels", title:"The Last Supper campaign, centre", link:"https://www.instagram.com/p/DSGNEiYiFb8/", thumb:"assets/work/apparels-supper-2.jpg", strip:1, photos:true},
  {service:"branding", brand:"SQUAD Apparels", title:"The Last Supper campaign, right", link:"https://www.instagram.com/p/DSGNC31CKXw/", thumb:"assets/work/apparels-supper-3.jpg", photos:true},
  {service:"branding", brand:"SQUAD Apparels", title:"Pixel hoodie", link:"https://www.instagram.com/p/DWn8DcBCFWO/", thumb:"assets/work/apparels-pixel.jpg", strip:5, photos:true},
  {service:"branding", brand:"SQUAD Apparels", title:"Peak Pink Hoodie", link:"https://www.instagram.com/p/DVEYBHPiKI9/", thumb:"assets/work/apparels-pink.jpg", strip:3, photos:true},
  {service:"branding", brand:"SQUAD Apparels", title:"Your daily comfort", link:"https://www.instagram.com/reel/DXuZ4WviHoN/", thumb:"assets/work/apparels-burgundy.jpg"},
  {service:"branding", brand:"SQUAD Apparels", title:"Turn into art", link:"https://www.instagram.com/p/DVl5gP3CLO7/", thumb:"assets/work/apparels-art.jpg", photos:true},
  {service:"branding", brand:"SQUAD Apparels", title:"Kids set", link:"https://www.instagram.com/reel/DVlQhICCBsR/", thumb:"assets/work/apparels-kids.jpg"},
  {service:"branding", brand:"SQUAD Apparels", title:"Snow campaign", link:"https://www.instagram.com/p/DS5R3RRCLGS/", thumb:"assets/work/apparels-snow.jpg"},
  {service:"branding", brand:"TrueScale Systems", title:"Office signage", link:"assets/work/truescale-office.jpg", wide:true},
  {service:"branding", brand:"TrueScale Systems", title:"Brand guidelines", link:"assets/work/truescale-cover.jpg", wide:true},
  {service:"branding", brand:"TrueScale Systems", title:"Reception wall", link:"assets/work/truescale-lobby.jpg", wide:true},
  {service:"branding", brand:"TrueScale Systems", title:"Logo anatomy", link:"assets/work/truescale-anatomy.jpg", wide:true},
  {service:"branding", brand:"TrueScale Systems", title:"Color system", link:"assets/work/truescale-colors.jpg", wide:true},
  {service:"branding", brand:"TrueScale Systems", title:"Typography", link:"assets/work/truescale-type.jpg", wide:true},
  {service:"branding", brand:"TrueScale Systems", title:"Business cards", link:"assets/work/truescale-cards.jpg", wide:true},
  {service:"branding", brand:"TrueScale Systems", title:"Notebook and folder", link:"assets/work/truescale-notebooks.jpg", wide:true, strip:2, stripThumb:"assets/work/truescale-notebooks-tall.jpg"},
  {service:"branding", brand:"TrueScale Systems", title:"Signage and app icon", link:"assets/work/truescale-signs.jpg", wide:true},
  {service:"branding", brand:"TrueScale Systems", title:"Uniforms", link:"assets/work/truescale-shirts.jpg", wide:true, strip:6, stripThumb:"assets/work/truescale-shirts-tall.jpg"},
  {service:"branding", brand:"TrueScale Systems", title:"Car, laptop and box", link:"assets/work/truescale-car.jpg", wide:true},
  {service:"branding", brand:"TrueScale Systems", title:"Packaging and website", link:"assets/work/truescale-web.jpg", wide:true, strip:4, stripThumb:"assets/work/truescale-web-tall.jpg"},
];
