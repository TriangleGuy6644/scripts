#!/bin/sh
TYPE=$(gum choose "fix" "feat" "docs" "style" "refactor" "test" "chore" "revert")
SCOPE=$(gum input --placeholder "scope...")
test -n "$SCOPE" && SCOPE="($SCOPE)"
SUMMARY=$(gum input --value "$TYPE$SCOPE: " --placeholder "summary...")
DESCRIPTION=$(gum write --placeholder "description...")
gum confirm "commit changes?" && git add . && git commit -m "$SUMMARY" -m "$DESCRIPTION" && git push
