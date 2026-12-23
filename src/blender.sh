set -e
sudo apt-get update -qq
sudo apt-get install -y -qq ffmpeg libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libxkbcommon0 libsm6 >/dev/null
if [ ! -x blender/blender ]; then
  ok=""
  for url in \
    https://ftp.nluug.nl/pub/graphics/blender/release/Blender4.2/blender-4.2.3-linux-x64.tar.xz \
    https://mirror.clarkson.edu/blender/release/Blender4.2/blender-4.2.3-linux-x64.tar.xz \
    https://download.blender.org/release/Blender4.2/blender-4.2.3-linux-x64.tar.xz \
    https://mirrors.ocf.berkeley.edu/blender/release/Blender4.2/blender-4.2.3-linux-x64.tar.xz; do
    echo "tentando $url"
    if curl -fsSL --retry 3 --retry-delay 5 --connect-timeout 30 -o b.tar.xz "$url"; then ok=1; break; fi
    rm -f b.tar.xz; sleep 3
  done
  [ -n "$ok" ] || { echo "ERRO: nenhum mirror baixou o Blender"; exit 1; }
  mkdir -p blender; tar -xf b.tar.xz -C blender --strip-components=1; rm b.tar.xz
fi
./blender/blender --version | head -1
