#!/usr/bin/env bash
# Copies the media used by the site from the old Wix site into assets/media/.
# Run once (GitHub Actions does it); the files are then served from this repo.
set -u
mkdir -p assets/media
get() { # url, file
  if [ ! -s "assets/media/$2" ]; then
    curl -fsSL --retry 3 -o "assets/media/$2" "$1" || { echo "FAILED $2"; rm -f "assets/media/$2"; }
  fi
}
W=https://static.wixstatic.com/media
V=https://video.wixstatic.com/video
get "$W/0ded83_b026dd1f182b46c2bbc9cab7c3b5c0e8f000.jpg" hero.jpg
get "$W/0ded83_6c4d1a6e02f1472796e904fb55586709f000.jpg" band.jpg
get "$V/0ded83_b026dd1f182b46c2bbc9cab7c3b5c0e8/1080p/mp4/file.mp4" hero.mp4
get "$V/0ded83_6c4d1a6e02f1472796e904fb55586709/1080p/mp4/file.mp4" band.mp4
[ -s assets/media/hero.mp4 ] || get "$V/0ded83_b026dd1f182b46c2bbc9cab7c3b5c0e8/720p/mp4/file.mp4" hero.mp4
[ -s assets/media/band.mp4 ] || get "$V/0ded83_6c4d1a6e02f1472796e904fb55586709/720p/mp4/file.mp4" band.mp4
get "$W/0ded83_898d608092514682a244238ef191b012~mv2.jpg" espresso.jpg
get "$W/0ded83_ff5ee7076d82439089db9b9b051f10b1~mv2.jpg" brewing.jpg
get "$W/0ded83_6e712864426541199b76ba61d6648128~mv2.png" signature.png
get "$W/0ded83_140b217a504848418fab589034943e5d~mv2.png" tea.png
get "$W/0ded83_7522ba6d1c3141b6816fa0a1ed11096a~mv2.png" buy.png
get "$W/0ded83_35f6e2abbf0d4b588aedf37265e42cfa~mv2.png" eat.png
ls -la assets/media
