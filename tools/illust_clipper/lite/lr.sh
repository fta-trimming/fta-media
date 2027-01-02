for w in 0 1 2 3; do PG=lite FR=lfr timeout 1700 node r.js 306 $w 4 >lw$w.log 2>&1 & done; wait; ls lfr/*.jpg | wc -l
