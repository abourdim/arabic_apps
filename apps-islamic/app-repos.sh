# Where each app of the hub lives. The scripts of this folder load this file: source "$SCRIPT_DIR/app-repos.sh"
#
# Most apps are folders of the arabic_apps repo, next to this one. A few still have a GitHub repo of their own.
# ./02_clone_all.sh fills repos/ with one entry per app: a link to its folder, or a clone of its own repo.

GITHUB_USER="abourdim"
HUB_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APPS_ROOT="$(dirname "$HUB_DIR")"
APPS_REPO="arabic_apps"
OWN_REPOS="fihris halqa sada satellites"   # also in app.js, screenshot.js and gen-missing-thumbs.js
OTHER_REPOS="flyers"                       # used by launcher.sh, not an app of the hub
NOT_APPS="apps-islamic android-catalog"    # on the site, but not apps of the hub

has_own_repo() { case " $OWN_REPOS $OTHER_REPOS " in *" $1 "*) return 0 ;; *) return 1 ;; esac; }

# The names of all apps, one per line: the folders with a web page, the folders already in the hub, and the apps with their own repo
list_apps() {
  python3 - "$APPS_ROOT" "$HUB_DIR/apps-data.json" "$OWN_REPOS" "$NOT_APPS" <<'PY'
import json, os, sys
root, data_file, own, not_apps = sys.argv[1:]
names = set(open(os.path.join(root, "tools/site_folders.txt")).read().split())
names |= {app["name"] for app in json.load(open(data_file, encoding="utf-8"))["apps"]}
names = {name for name in names if os.path.isdir(os.path.join(root, name))} | set(own.split())
print("\n".join(sorted(names - set(not_apps.split()))))
PY
}

app_url() {
  if has_own_repo "$1"; then echo "https://$GITHUB_USER.github.io/$1/"; else echo "https://$GITHUB_USER.github.io/$APPS_REPO/$1/"; fi
}

# The last commit that changed an app
app_sha() {
  if has_own_repo "$1"; then
    git ls-remote "https://github.com/$GITHUB_USER/$1.git" HEAD 2>/dev/null | cut -f1
  else
    git -C "$APPS_ROOT" log -1 --format=%H -- "$1"
  fi
}

app_readme() {
  if has_own_repo "$1"; then
    curl -sf "https://raw.githubusercontent.com/$GITHUB_USER/$1/HEAD/README.md" || true
  else
    cat "$APPS_ROOT/$1/README.md" 2>/dev/null || true
  fi
}

# The git repos behind repos/: arabic_apps, which holds all the links, and the clones
git_repos() {
  echo "$APPS_ROOT"
  local entry
  for entry in "$HUB_DIR"/repos/*/; do
    [ -d "$entry/.git" ] && echo "${entry%/}"
  done
  return 0
}

# Push the commits of one entry of git_repos. For arabic_apps, rebuild the site as well
push_repo() {
  if [ "$1" = "$APPS_ROOT" ]; then
    "$APPS_ROOT/tools/publish_site.sh" > /dev/null && git -C "$APPS_ROOT" push --quiet origin main gh-pages
  else
    git -C "$1" push --quiet
  fi
}

# Commit this folder, rebuild the site and push both branches of arabic_apps
publish_hub() {
  git -C "$HUB_DIR" add -A . || return 1
  if git -C "$HUB_DIR" diff --cached --quiet -- .; then
    echo "  Nothing new to commit"
  else
    git -C "$HUB_DIR" commit --quiet -m "$1" -- . || return 1
  fi
  push_repo "$APPS_ROOT"
}
