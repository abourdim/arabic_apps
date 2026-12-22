#!/bin/bash
# Put the web pages on the gh-pages branch, which GitHub Pages serves: ./tools/publish_site.sh   (then: git push origin gh-pages)
# The whole repo is about 2 GB and a GitHub Pages site may hold 1 GB, so the site has only the folders of tools/site_folders.txt,
# without the large source files of tools/not_on_site.txt. Both come from the last commit.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
export GIT_INDEX_FILE; GIT_INDEX_FILE=$(mktemp -u)
trap 'rm -f "$GIT_INDEX_FILE"' EXIT
git read-tree --empty
while read -r folder; do git read-tree --prefix="$folder/" "HEAD:$folder"; done < tools/site_folders.txt
tr '\n' '\0' < tools/not_on_site.txt | git update-index -z --force-remove --stdin
add() { git update-index --add --cacheinfo "100644,$(git rev-parse "HEAD:$1"),$2"; }
add index.html index.html
# The al-Massiri books link to these pages one level above their own folder
for page in bibliotheque plan livrables_fr; do add "koutoub-massiri-fr/$page.html" "$page.html"; done
git update-index --add --cacheinfo "100644,$(git hash-object -w --stdin < /dev/null),.nojekyll"
parent=$(git rev-parse -q --verify refs/heads/gh-pages || git rev-parse -q --verify refs/remotes/origin/gh-pages || true)
commit=$(git commit-tree "$(git write-tree)" ${parent:+-p "$parent"} -m "Publish the site from $(git rev-parse --short HEAD)")
git update-ref refs/heads/gh-pages "$commit"
echo "gh-pages is ready: $(git ls-tree -rl gh-pages | awk '{n++; s+=$4} END {printf "%d files, %d MB", n, s/1048576}')"
