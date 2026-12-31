# Contributing

Bug reports and ideas are welcome in the [issues](https://github.com/CodyRWhite/visio-stencils/issues). Please report security
problems [in private](SECURITY.md) instead.

## Changes

1. Make a branch for one topic, such as `feature/short-name`.
2. Follow [Adding a Device](docs/adding-a-device.md). Don't edit `assets/` by hand, and commit the source and the
   rebuilt files together.
3. Run the check: `python3 tools/check_repository.py`.
4. Open a pull request into `main`. Say what changes and how you tried it.

It can be merged when the checks pass and all comments are settled.

## What Never Gets Committed

Never commit vendor photos or vendor artwork, and don't put real serial numbers, host names or asset tags in the
Shape Data.
