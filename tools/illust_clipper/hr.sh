for w in 0 1 2 3; do PG=hind FR=hfr timeout 580 node r.js 1286 $w 4 >hw$w.log 2>&1 & done; wait; ls hfr/*.jpg | wc -l
