#!/bin/sh
# Synthetic fixture, not an account response; no provider key or execution.
set -eu
printf '%s\n' '{"handle":"example"}' > parameters.json
dagger -m github.com/shisan12323/socialmediascraper-dagger@v0.1.0 call preview \
  --operation-id tiktok_profile --parameters ./parameters.json
