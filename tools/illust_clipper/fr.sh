for w in 0 1 2 3; do PG=$1 FR=$2 timeout 575 node r.js $3 $w 4 >fw$w.log 2>&1 & done; wait; rm -f $2/*.t; ls $2/*.jpg | wc -l
